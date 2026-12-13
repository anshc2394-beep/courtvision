from data import load_players
from stats import filter_players, top_n

players = load_players("players.json")



print(top_n(filter_players(players, "SA"), "ppg", 3))