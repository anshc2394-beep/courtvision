import json
# Bring in Player so JSON records can be converted into player objects.
from courtvision.models import Player
from courtvision.exceptions import DataError

def load_players(path):
    """Load player data from a JSON file and turn each entry into a Player."""
    try:
        with open(path, "r") as file:
            raw = json.load(file)
    except FileNotFoundError as err:
        raise DataError(f"{path} is not found") from err
    except json.JSONDecodeError as err:
        raise DataError(f"{path} contains malformed JSON data") from err
    else:
        if not isinstance(raw, list):
            raise DataError(f"{path}: Expected a list of players, got {type(raw).__name__}")

    # Use the Player class to convert every dictionary into a Player object.
    players = []
    for i, d in enumerate(raw):
        if not isinstance(d, dict):
            raise DataError(f"{path}: Expected a dictionary at index {i}, got {type(d).__name__}")
        try:
            p = Player.from_dict(d)
        except ValueError as err:
            raise DataError(f"{path}: Invalid player at index {i} ({d.get('name', 'Unknown')}): {err}") from err
        else:
            players.append(p)
    return players
