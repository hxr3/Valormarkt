from vlrdevapi.search import search_teams

teams = search_teams("sentinels")

for t in teams:
    print(t.name, t.team_id)