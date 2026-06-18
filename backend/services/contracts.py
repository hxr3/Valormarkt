import csv
import urllib.request
from sqlalchemy import func
from backend.db.database import SessionLocal
from backend.db.models import Contract, Player

CONTRACT_CSV_URL = (
    "https://docs.google.com/spreadsheets/d/e/"
    "2PACX-1vRmmWiBmMMD43m5VtZq54nKlmj0ZtythsA1qCpegwx-iRptx2HEsG0T3cQlG1r2AIiKxBWnaurJZQ9Q/"
    "pub?output=csv"
)


def _parse_contract_rows(text: str):
    lines = [line for line in text.splitlines() if line.strip()]
    reader = csv.reader(lines)
    rows = list(reader)

    if len(rows) < 2:
        return []

    header = rows[1]
    result = []
    for row in rows[2:]:
        if len(row) < len(header):
            continue
        result.append(dict(zip(header, row)))

    return result


def refresh_contracts():
    session = SessionLocal()
    try:
        with urllib.request.urlopen(CONTRACT_CSV_URL) as response:
            text = response.read().decode("utf-8")

        contract_rows = _parse_contract_rows(text)

        for row in contract_rows:
            handle = row.get("Official Tournament Handle", "").strip()
            if not handle:
                continue

            handle_key = handle.lower().strip()
            team = row.get("Team", "").strip()
            team_key = team.lower().strip()

            contract = (
                session.query(Contract)
                .filter(
                    func.lower(func.trim(Contract.official_handle)) == handle_key,
                    func.lower(func.trim(Contract.team)) == team_key,
                )
                .first()
            )

            if not contract:
                contract = Contract(
                    official_handle=handle_key,
                    team=team,
                )
            else:
                contract.official_handle = handle_key
                contract.team = team

            contract.league = row.get("League", "").strip()
            contract.role = row.get("Role", "").strip()
            contract.legal_first_name = row.get("Legal First Name", "").strip()
            contract.legal_family_name = row.get("Legal Family Name", "").strip()
            contract.contract_end = row.get("End Date (Month Day, Year)", "").strip()
            contract.resident_status = row.get("Resident Status", "").strip()
            contract.roster_status = row.get("Roster Status", "").strip()
            contract.team_tag = row.get("Team Tag", "").strip()
            contract.team_contact_information = row.get("Team Contact Information", "").strip()

            if contract.player_id is None:
                player = (
                    session.query(Player)
                    .filter(func.lower(func.trim(Player.ign)) == handle_key)
                    .first()
                )
                if player:
                    contract.player_id = player.id

            session.add(contract)

        session.commit()

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()


def get_contract_for_player(handle: str):
    session = SessionLocal()
    try:
        handle_key = handle.strip().lower()
        contract = (
            session.query(Contract)
            .filter(func.lower(func.trim(Contract.official_handle)) == handle_key)
            .first()
        )
        return contract
    finally:
        session.close()
