import json
# Bring in Player so JSON records can be converted into player objects.
from courtvision.models import Player

def load_players(path):
    """Load player data from a JSON file and turn each entry into a Player."""
    with open(path, "r") as file:
        raw = json.load(file)
    # Use the Player class to convert every dictionary into a Player object.
    return [Player.from_dict(d) for d in raw]