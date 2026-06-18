from vlrdevapi.players import agent_stats


ROLE_MAP = {

    "jett": "duelist",
    "neon": "duelist",
    "raze": "duelist",
    "phoenix": "duelist",
    "yoru": "duelist",
    "waylay": "duelist",

    "omen": "smoke",
    "brimstone": "smoke",
    "viper": "smoke",
    "astra": "smoke",
    "clove": "smoke",
    "harbor": "smoke",

    "killjoy": "sentinel",
    "cypher": "sentinel",
    "sage": "sentinel",
    "chamber": "sentinel",
    "vyse": "sentinel",

    "sova": "initiator",
    "fade": "initiator",
    "skye": "initiator",
    "kayo": "initiator",
    "gekko": "initiator",
    "breach": "initiator",

}



def get_player_roles(player_id: int):

    stats = agent_stats(
        player_id=player_id
    )


    if not stats:
        return {
            "agents": [],
            "roles": []
        }



    filtered = [

        s

        for s in stats

        if s.agent
        and s.agent.lower() != "all"

    ]



    filtered.sort(

        key=lambda x: x.usage_count or 0,

        reverse=True

    )



    top_agents = filtered[:2]



    roles = set()



    for agent in top_agents:


        role = ROLE_MAP.get(

            agent.agent.lower()

        )


        if role:

            roles.add(role)



    return {


        "agents": [

            {

                "agent": a.agent,

                "usage": a.usage_count,

                "rating": a.rating

            }

            for a in top_agents

        ],


        "roles": list(roles)

    }

