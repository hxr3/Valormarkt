from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.encoders import jsonable_encoder


from vlrdevapi import (
    matches as vlr_matches,
    events as vlr_events,
    series as vlr_series
)

from vlrdevapi.exceptions import (
    DataNotFoundError,
    NetworkError,
    RateLimitError,
    ScrapingError,
    VlrdevapiError,
)


from vlrdevapi.search import (
    search_players,
    search_teams
)


from vlrdevapi.players import profile


import vlrdevapi.players as vlr_players
import vlrdevapi.teams as vlr_teams



from backend.db.database import (
    init_db,
    Base,
    engine
)


from backend.services.contracts import (
    get_contract_for_player,
    refresh_contracts
)


from backend.services.player_valuation import (
    register_player_value,
    register_player_value_by_id
)


from backend.services.team_tier import (
    get_team_tier
)


from backend.services.player_roles import (
    get_player_roles
)


from backend.services.player_cache import (
    get_cached_player,
    save_player
)


from backend.api.routes.team_builder import (
    router as team_builder_router
)


from backend.api.routes import players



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

        print(
            "Contract sync failed:",
            e
        )







# -------------------------
# ROOT
# -------------------------


@app.get("/")
def root():

    return {

        "status":"ok",

        "available_routes":[

            "/matches/upcoming",

            "/matches/live",

            "/matches/completed",

            "/events",

            "/team/{name}",

            "/player/{name}",

            "/search/{query}"

        ]

    }






# -------------------------
# HELPERS
# -------------------------


def _serialize(result):

    return jsonable_encoder(
        result
    )





def _handle_vlr_errors(
    func,
    *args,
    **kwargs
):

    try:

        return _serialize(
            func(
                *args,
                **kwargs
            )
        )


    except RateLimitError as e:

        raise HTTPException(
            429,
            str(e)
        )


    except NetworkError as e:

        raise HTTPException(
            502,
            str(e)
        )


    except VlrdevapiError as e:

        raise HTTPException(
            503,
            str(e)
        )


    except Exception as e:

        raise HTTPException(
            500,
            str(e)
        )






# -------------------------
# MATCHES
# -------------------------


@app.get("/matches/upcoming")
def upcoming_matches(
    limit:int|None=Query(None,gt=0),
    page:int|None=Query(None,gt=0)
):

    return _handle_vlr_errors(

        vlr_matches.upcoming,

        limit=limit,

        page=page

    )




@app.get("/matches/live")
def live_matches(
    limit:int|None=Query(None,gt=0)
):

    return _handle_vlr_errors(

        vlr_matches.live,

        limit=limit

    )





@app.get("/matches/completed")
def completed_matches(
    limit:int|None=Query(None,gt=0),
    page:int|None=Query(None,gt=0)
):

    return _handle_vlr_errors(

        vlr_matches.completed,

        limit=limit,

        page=page

    )







# -------------------------
# EVENTS
# -------------------------


@app.get("/events")
def events(

    tier:str|None="all",

    region:str|None=None,

    status:str|None="all",

    page:int=1,

    limit:int|None=None

):

    return _handle_vlr_errors(

        vlr_events.list_events,

        tier=tier,

        region=region,

        status=status,

        page=page,

        limit=limit

    )





@app.get("/events/{event_id}")
def event_info(event_id:int):

    return _handle_vlr_errors(

        vlr_events.info,

        event_id=event_id

    )





@app.get("/events/{event_id}/matches")
def event_matches(

    event_id:int,

    stage:str|None=None,

    limit:int|None=None

):

    return _handle_vlr_errors(

        vlr_events.matches,

        event_id=event_id,

        stage=stage,

        limit=limit

    )





@app.get("/events/{event_id}/standings")
def standings(

    event_id:int,

    stage:str|None=None

):

    return _handle_vlr_errors(

        vlr_events.standings,

        event_id=event_id,

        stage=stage

    )
# -------------------------
# SERIES
# -------------------------


@app.get("/series/{match_id}")
def series_info(match_id:int):

    return _handle_vlr_errors(

        vlr_series.info,

        match_id=match_id

    )





@app.get("/series/{match_id}/maps")
def series_maps(

    match_id:int,

    limit:int|None=None

):

    return _handle_vlr_errors(

        vlr_series.matches,

        series_id=match_id,

        limit=limit

    )







# -------------------------
# PLAYER CACHE PROFILE
# -------------------------


@app.get("/player/{name}")
def get_player(name:str):


    results = search_players(name)



    if not results:

        return {

            "error":"not found"

        }




    player_id = results[0].player_id




    # -------------------------
    # DATABASE FIRST
    # -------------------------


    cached = get_cached_player(
        player_id
    )


    if cached:


        return {


            "id":cached.vlr_id,


            "handle":cached.ign,


            "real_name":cached.real_name,


            "country":cached.country,


            "team":cached.current_team,


            "Value":{


                "market_value":cached.valuation


            },


            "cached":True

        }







    # -------------------------
    # FETCH FROM VLR
    # -------------------------


    player = profile(
        player_id
    )




    team_name = None


    if player.current_teams:


        team_name = (
            player.current_teams[0].name
        )




    tier = get_team_tier(
        team_name
    )




    roles = get_player_roles(

        player.player_id

    )






    contract = None



    if tier == "tier_1":


        contract = get_contract_for_player(

            player.handle

        )





    contract_data = "N/A"



    if contract:


        contract_data = {


            "league":
            contract.league,


            "role":
            contract.role,


            "contract_end":
            contract.contract_end,


            "roster_status":
            contract.roster_status,


            "team_contact_information":
            contract.team_contact_information

        }






    try:


        raw_value = register_player_value(

            name

        )



        valuation = {


            "tier":
            raw_value.get("tier"),


            "performance":
            raw_value.get("performance"),


            "market_value":
            raw_value.get("market_value")


        }



    except Exception as e:



        valuation = {


            "error":
            str(e),


            "market_value":
            None

        }







    try:


        last_matches = _handle_vlr_errors(

            vlr_players.matches,

            player_id=player.player_id,

            limit=5

        )


    except Exception:


        last_matches = []








    past_teams = []



    for t in getattr(player,"past_teams",[]):


        past_teams.append({


            "id":
            getattr(t,"id",None),


            "name":
            getattr(t,"name",None),


            "role":
            getattr(t,"role",None)


        })







    response = {



        "id":
        player.player_id,


        "handle":
        player.handle,


        "real_name":
        player.real_name,


        "country":
        player.country,


        "team":
        team_name,


        "tier":
        tier,


        "roles":
        roles,


        "contract":
        contract_data,


        "Value":
        valuation,



        "socials":[


            {

                "label":s.label,

                "url":s.url

            }


            for s in player.socials


        ],



        "last_matches":
        last_matches,



        "past_teams":
        past_teams



    }






    # -------------------------
    # SAVE SQL CACHE
    # -------------------------


    save_player(

        response

    )



    return response







# -------------------------
# TEAM
# -------------------------


@app.get("/team/{name}")
def get_team(name:str):


    results = search_teams(name)



    if not results:

        return {

            "error":"not found"

        }



    team_info = vlr_teams.info(

        results[0].team_id

    )



    roster = _handle_vlr_errors(

        vlr_teams.roster,

        team_id=team_info.team_id

    )



    players_data = []

    total_value = 0




    for member in roster:


        player_id = getattr(

            member,

            "player_id",

            None

        )


        handle = getattr(

            member,

            "ign",

            None

        )



        value = None



        if player_id:


            try:


                info = register_player_value_by_id(

                    player_id

                )


                value = info.get(

                    "market_value"

                )



            except Exception:


                pass




        if isinstance(value,(int,float)):

            total_value += value






        players_data.append({


            "id":
            player_id,


            "handle":
            handle,


            "market_value":
            value


        })






    return {


        "id":
        team_info.team_id,


        "name":
        team_info.name,


        "tag":
        team_info.tag,


        "players":
        players_data,


        "total_market_value":
        total_value


    }









# -------------------------
# TEAM BUILDER
# -------------------------


app.include_router(
    team_builder_router
)


app.include_router(
    players.router
)





from backend.services.team_optimizer import optimize_team



@app.post("/team-builder/recommend")
def recommend_team():


    all_players = players.get_all_players()



    return optimize_team(

        all_players

    )









# -------------------------
# ANALYTICS
# -------------------------


from backend.services.player_form import calculate_form

from backend.services.market_adjustment import adjust_value





@app.get("/player/{name}/analytics")
def player_analytics(name:str):


    player = get_player(name)



    matches = (

        player.get("last_matches")

        if isinstance(player,dict)

        else []

    )



    form = calculate_form(

        matches or []

    )



    value = (

        player.get("Value",{})

        .get("market_value")

    )



    adjusted = adjust_value(

        value,

        form.get("form_score")

    )



    return {


        "player":
        name,


        "form":
        form,


        "market_value":
        adjusted


    }









# -------------------------
# UNIVERSAL SEARCH
# -------------------------


@app.get("/search/{query}")
def universal_search(query:str):


    output=[]



    player_results = search_players(query)



    for p in player_results[:5]:


        output.append({


            "type":
            "player",


            "id":
            p.player_id,


            "handle":
            getattr(p,"ign",None),


            "real_name":
            getattr(p,"real_name",None),


            "country":
            getattr(p,"country",None)



        })






    team_results = search_teams(query)



    for t in team_results[:5]:


        output.append({


            "type":
            "team",


            "id":
            t.team_id,


            "name":
            getattr(t,"name",None),


            "country":
            getattr(t,"country",None)



        })




    return output