import json

def load_players(path):
    with open(path, "r") as file:
        players = json.load(file)
    return players


