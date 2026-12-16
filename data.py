import json
from models import Player

def load_players(path):
    with open(path, "r") as file:
        raw = json.load(file)
    return [Player.from_dict(d) for d in raw]