VCT_ORGS = {
    # Americas
    "100 Thieves",
    "Cloud9",
    "Evil Geniuses",
    "FURIA",
    "KRÜ Visa",
    "Leviatán Esports",
    "LOUD",
    "MIBR",
    "NRG",
    "Sentinels",
    "G2 Esports",
    "ENVY",

    # EMEA
    "Team Heretics",
    "Team Vitality",
    "FNATIC",
    "FUT Esports",
    "Eternal Fire",
    "Karmine Corp",
    "BBL Esports",
    "GIANTX",
    "NAVI",
    "Gentle Mates",
    "Team Liquid",
    "PCIFIC Esports",

    # Pacific
    "Paper Rex",
    "NONGSHIM REDFORCE",
    "T1",
    "Kiwoom DRX",
    "GLOBAL ESPORTS",
    "FULL SENSE",
    "Rex Regum Qeon",
    "Gen.G",
    "DetonatioN FocusMe",
    "ZETA DIVISION",
    "VARREL",
    "Team Secret",

    # China
    "EDWARD Gaming",
    "Xi Lai Gaming",
    "Bilibili Gaming",
    "ALL GAMERS",
    "DRAGON RANGER GAMING",
    "TYLOO GAMING",
    "JD GAMING",
    "TITAN ESPORTS CLUB",
    "Trace Esports",
    "FunPlus Phoenix",
    "WOLVES ESPORTS",
    "NOVA ESPORTS",
}

NORMALIZED_VCT_ORGS = {
    team.casefold().strip()
    for team in VCT_ORGS
}

def get_team_tier(team_name: str | None, event_name: str | None = None) -> str:
    if not team_name:
        return "tier_2"

    if team_name.casefold().strip() in NORMALIZED_VCT_ORGS:
        return "tier_1"

    return "tier_2"