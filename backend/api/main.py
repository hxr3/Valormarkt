from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.encoders import jsonable_encoder
from vlrdevapi import matches as vlr_matches, events as vlr_events, series as vlr_series
from vlrdevapi.exceptions import (
    DataNotFoundError,
    NetworkError,
    RateLimitError,
    ScrapingError,
    VlrdevapiError,
)
from vlrdevapi.search import search_players, search_teams
from vlrdevapi.players import profile
import vlrdevapi.players as vlr_players
import vlrdevapi.teams as vlr_teams

from backend.db.database import init_db
from backend.services.contracts import get_contract_for_player, refresh_contracts
from backend.services.player_valuation import register_player_value, register_player_value_by_id
from backend.services.team_tier import get_team_tier
from backend.api.routes.team_builder import (
    router as team_builder_router
)
from backend.db.database import Base, engine
from backend.db import models
from backend.api.routes import players
from backend.services.player_roles import get_player_roles


Base.metadata.create_all(
    bind=engine
)


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.on_event("startup")
def startup_event():
    init_db()
    try:
        refresh_contracts()
    except Exception as e:
        print("Contract sync failed:", e)


# -------------------------
# ROOT
# -------------------------
@app.get("/")
def root():
    return {
        "status": "ok",
        "available_routes": [
            "/matches/upcoming",
            "/matches/live",
            "/matches/completed",
            "/events",
            "/events/{event_id}",
            "/events/{event_id}/matches",
            "/events/{event_id}/match-summary",
            "/events/{event_id}/standings",
            "/events/{event_id}/teams",
            "/events/{event_id}/stages",
            "/series/{match_id}",
            "/series/{match_id}/maps",
            "/team/{name}",
            "/models",
            "/exceptions/types",
        ],
    }


# -------------------------
# HELPERS
# -------------------------

def _serialize(result):
    return jsonable_encoder(result)


def _handle_vlr_errors(func, *args, **kwargs):
    try:
        return _serialize(func(*args, **kwargs))
    except RateLimitError as e:
        raise HTTPException(status_code=429, detail=str(e))
    except NetworkError as e:
        raise HTTPException(status_code=502, detail=str(e))
    except VlrdevapiError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def _extract_model_metadata(module):
    models = {}
    for name in dir(module):
        if name.startswith("_"):
            continue
        model = getattr(module, name)
        if isinstance(model, type):
            annotations = getattr(model, "__annotations__", None)
            if annotations:
                models[name] = {"fields": annotations}
    return models


def _exception_metadata():
    exception_types = [
        DataNotFoundError,
        NetworkError,
        RateLimitError,
        ScrapingError,
        VlrdevapiError,
    ]
    return [
        {
            "name": exc.__name__,
            "base": exc.__base__.__name__,
            "module": exc.__module__,
        }
        for exc in exception_types
    ]


@app.get("/matches/upcoming")
def get_upcoming_matches(limit: int | None = Query(None, gt=0), page: int | None = Query(None, gt=0)):
    return _handle_vlr_errors(vlr_matches.upcoming, limit=limit, page=page)


@app.get("/matches/live")
def get_live_matches(limit: int | None = Query(None, gt=0)):
    return _handle_vlr_errors(vlr_matches.live, limit=limit)


@app.get("/matches/completed")
def get_completed_matches(limit: int | None = Query(None, gt=0), page: int | None = Query(None, gt=0)):
    return _handle_vlr_errors(vlr_matches.completed, limit=limit, page=page)


@app.get("/events")
def list_events(
    tier: str | None = Query("all"),
    region: str | None = Query(None),
    status: str | None = Query("all"),
    page: int = Query(1, gt=0),
    limit: int | None = Query(None, gt=0),
):
    return _handle_vlr_errors(
        vlr_events.list_events,
        tier=tier,
        region=region,
        status=status,
        page=page,
        limit=limit,
    )


@app.get("/events/{event_id}")
def event_info(event_id: int):
    return _handle_vlr_errors(vlr_events.info, event_id=event_id)


@app.get("/events/{event_id}/matches")
def event_matches(event_id: int, stage: str | None = Query(None), limit: int | None = Query(None, gt=0)):
    return _handle_vlr_errors(vlr_events.matches, event_id=event_id, stage=stage, limit=limit)


@app.get("/events/{event_id}/match-summary")
def event_match_summary(event_id: int):
    return _handle_vlr_errors(vlr_events.match_summary, event_id=event_id)


@app.get("/events/{event_id}/standings")
def event_standings(event_id: int, stage: str | None = Query(None)):
    return _handle_vlr_errors(vlr_events.standings, event_id=event_id, stage=stage)


@app.get("/events/{event_id}/teams")
def event_teams(event_id: int):
    return _handle_vlr_errors(vlr_events.teams, event_id=event_id)


@app.get("/events/{event_id}/stages")
def event_stages(event_id: int):
    return _handle_vlr_errors(vlr_events.stages, event_id=event_id)


@app.get("/series/{match_id}")
def series_info(match_id: int):
    return _handle_vlr_errors(vlr_series.info, match_id=match_id)


@app.get("/series/{match_id}/maps")
def series_maps(match_id: int, limit: int | None = Query(None, gt=0)):
    return _handle_vlr_errors(vlr_series.matches, series_id=match_id, limit=limit)


@app.get("/models")
def model_overview():
    return {
        "matches": _extract_model_metadata(vlr_matches.models),
        "events": _extract_model_metadata(vlr_events.models),
        "series": _extract_model_metadata(vlr_series.models),
    }


@app.get("/exceptions/types")
def exception_types():
    return {
        "exceptions": _exception_metadata(),
        "note": "These are handled and translated to standard HTTP response codes.",
    }


# -------------------------
# INTERNAL HELPER (reused logic)
# -------------------------
def fetch_player_data(name: str):
    results = search_players(name)

    if not results:
        return None

    player = profile(results[0].player_id)

    return player

@app.get("/player/{name}")
def get_player(name: str):
    results = search_players(name)

    if not results:
        return {"error": "not found"}

    player = profile(results[0].player_id)

    team = player.current_teams[0].name if player.current_teams else None
    tier = get_team_tier(team)
    contract = None
    roles = get_player_roles(
    player.player_id
)

    if tier == "tier_1":
        contract = get_contract_for_player(player.handle)

    contract_data = "N/A"
    if tier == "tier_1" and contract is not None:
        contract_data = {
            "league": contract.league,
            "role": contract.role,
            "contract_end": contract.contract_end,
            "roster_status": contract.roster_status,
            "team_contact_information": contract.team_contact_information,
        }

    past_teams = [
        {
            "id": team.id,
            "name": team.name,
            "role": team.role,
            "joined_date": team.joined_date.isoformat() if getattr(team, "joined_date", None) is not None else None,
            "left_date": team.left_date.isoformat() if getattr(team, "left_date", None) is not None else None,
        }
        for team in getattr(player, "past_teams", [])
    ]

    # -------------------------
    # COMPUTE VALUATION
    # -------------------------
    try:
        raw_valuation = register_player_value(name)
        valuation = {
            "tier": raw_valuation.get("tier"),
            "performance": raw_valuation.get("performance"),
            "market_value": raw_valuation.get("market_value"),
        } if isinstance(raw_valuation, dict) else raw_valuation
    except Exception as e:
        valuation = {
            "error": str(e),
            "value": None,
        }

    last_matches = []
    try:
        last_matches = _handle_vlr_errors(vlr_players.matches, player_id=player.player_id, limit=5)
    except HTTPException:
        last_matches = []

    return {
        "id": player.player_id,
        "handle": player.handle,
        "real_name": player.real_name,
        "country": player.country,
        "team": team,
        "tier": tier,
        "roles": roles,
        "contract": contract_data,
        "Value": valuation,
        "socials": [
            {"label": s.label, "url": s.url}
            for s in player.socials
        ],
        "last_matches": last_matches,
        "past_teams": past_teams,
        
    }


@app.get("/team/{name}")
def get_team(name: str):
    results = search_teams(name)

    if not results:
        return {"error": "not found"}

    team_result = results[0]
    team_info = vlr_teams.info(team_result.team_id)

    if not team_info:
        return {"error": "not found"}

    roster = _handle_vlr_errors(vlr_teams.roster, team_id=team_info.team_id)

    total_market_value = 0
    players = []

    for member in roster:
        player_id = getattr(member, "player_id", None) if not isinstance(member, dict) else member.get("player_id")
        handle = getattr(member, "ign", None) if not isinstance(member, dict) else member.get("ign")
        real_name = getattr(member, "real_name", None) if not isinstance(member, dict) else member.get("real_name")
        role = getattr(member, "role", None) if not isinstance(member, dict) else member.get("role")
        country = getattr(member, "country", None) if not isinstance(member, dict) else member.get("country")

        market_info = None
        market_value = None

        if player_id is not None:
            try:
                market_info = register_player_value_by_id(player_id)
                market_value = market_info.get("market_value") if isinstance(market_info, dict) else None
            except Exception as e:
                market_info = {"error": str(e)}

        if isinstance(market_value, int):
            total_market_value += market_value

        players.append({
            "id": player_id,
            "handle": handle,
            "real_name": real_name,
            "role": role,
            "country": country,
            "market_value": market_value,
            "valuation": market_info,
        })

    last_matches = _handle_vlr_errors(
        vlr_teams.completed_matches,
        team_id=team_info.team_id,
        limit=5,
    )

    return {
        "id": team_info.team_id,
        "name": team_info.name,
        "tag": team_info.tag,
        "country": team_info.country,
        "players": players,
        "total_market_value": total_market_value,
        "last_matches": last_matches,
    }

from backend.api.routes.team_builder import router as team_builder_router

app.include_router(team_builder_router)
app.include_router(players.router)
from backend.services.team_optimizer import optimize_team
@app.post("/team-builder/recommend")
def recommend_team():


    players = players.get_all_players()


    return optimize_team(players)

from backend.services.player_form import calculate_form
from backend.services.market_adjustment import adjust_value

@app.get("/player/{name}/analytics")
def player_analytics(name:str):


    player = get_player(name)


    # get_player returns a dict; use its last_matches if available
    matches = player.get("last_matches") if isinstance(player, dict) else []
    if matches is None:
        matches = []


    form = calculate_form(
        matches
    )


    # extract market value from the player valuation structure
    market_value = None
    if isinstance(player, dict):
        val = player.get("Value")
        if isinstance(val, dict):
            market_value = val.get("market_value")
        else:
            market_value = val

    new_value = adjust_value(market_value, form.get("form_score"))

    return {
        "player": name,
        "form": form,
        "market_value": new_value,
    }

@app.get("/players/search/{name}")
def search_players_route(name: str):

    results = search_players(name)

    print(results[0])

    return {"ok": True}


    return players