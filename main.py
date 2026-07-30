import argparse
import csv
import json
import re
from datetime import datetime
from pathlib import Path

DATE_REGEX = re.compile(r"^\d{4}-\d{2}-\d{2}$")

CLUBS_COLUMNS = {
    "club_id": "Id do Clube",
    "name": "Nome",
    "championship": "Campeonato",
    "founding_date": "Data de Fundação",
    "city": "Cidade",
    "state": "Estado",
    "country": "País",
    "stadium": "Estádio",
    "president": "Presidente",
    "nickname": "Apelido",
    "colors": "Cores",
}
PLAYERS_COLUMNS = {
    "club_id": "Id do Clube",
    "player_id": "Id do Jogador",
    "name": "Nome",
    "age": "Idade",
    "goals": "Gols",
    "debut_date": "Data de Estreia",
    "position": "Posição",
    "shirt_number": "Número da Camisa",
}
VALID_CHAMPIONSHIPS = {"SERIE A", "SERIE B"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Gera clubs.csv e players.csv a partir de um arquivo JSONL de clubes."
    )
    parser.add_argument("input_file", help="Caminho do arquivo JSONL de entrada.")
    return parser.parse_args()


def is_valid_date(value: object) -> bool:
    if not isinstance(value, str) or not DATE_REGEX.match(value):
        return False

    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        return False

    return True


def sanitize_field(value: object) -> object:
    if value is None:
        return ""

    return value


def sanitize_colors(value: object) -> str:
    if not isinstance(value, list):
        return ""

    return "|".join(str(color) for color in value)


def sanitize_club(data: dict) -> dict:
    if data.get("championship") not in VALID_CHAMPIONSHIPS:
        return {}

    club = {}
    for field in CLUBS_COLUMNS:
        value = data.get(field)

        if field == "colors":
            club[field] = sanitize_colors(value)
        elif field == "founding_date":
            club[field] = value if is_valid_date(value) else ""
        else:
            club[field] = sanitize_field(value)

    return club


def sanitize_player(player: dict, club_id: object) -> dict:
    sanitized_player = {}
    for field in PLAYERS_COLUMNS:
        value = player.get(field)

        if field == "club_id":
            sanitized_player[field] = sanitize_field(club_id)
        elif field == "debut_date":
            sanitized_player[field] = value if is_valid_date(value) else ""
        else:
            sanitized_player[field] = sanitize_field(value)

    return sanitized_player


def sanitize_data(data: object) -> tuple[dict, list]:
    if not isinstance(data, dict):
        return {}, []

    club = sanitize_club(data)
    if not club:
        return {}, []

    players = data.get("players", [])
    if not isinstance(players, list):
        players = []

    sanitized_players = [
        sanitize_player(player, club.get("club_id", ""))
        for player in players
        if isinstance(player, dict)
    ]

    return club, sanitized_players


def iter_jsonl_records(input_path: Path):
    with input_path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def generate_csv_files(input_path: Path) -> None:
    with (
        open("clubs.csv", "w", encoding="utf-8", newline="") as clubs_file,
        open("players.csv", "w", encoding="utf-8", newline="") as players_file,
    ):
        clubs_writer = csv.writer(clubs_file, quoting=csv.QUOTE_MINIMAL)
        players_writer = csv.writer(players_file, quoting=csv.QUOTE_MINIMAL)
        clubs_writer.writerow(CLUBS_COLUMNS.values())
        players_writer.writerow(PLAYERS_COLUMNS.values())

        for data in iter_jsonl_records(input_path):
            sanitized_clubs_data, sanitized_players_data = sanitize_data(data)
            if not sanitized_clubs_data:
                continue

            clubs_writer.writerow(sanitized_clubs_data.values())
            for player in sanitized_players_data:
                players_writer.writerow(player.values())


def main() -> None:
    args = parse_args()
    generate_csv_files(Path(args.input_file))


if __name__ == "__main__":
    main()
