from data import load_players
from stats import top_n

players = load_players("players.json")
print(top_n(players, "ppg", 3))
print(top_n(players, "apg", 3))
print(top_n(players, "rpg", 4))
print(top_n(players, "ppg", 100))
print(top_n(players, "ppg", 0))
print(top_n(players, "ppg", -2))
print(top_n([], "ppg", 3))
try:
    print(top_n(players, "steals", 3))
except ValueError as e:
    print(e)

original = players.copy()

top_n(players, "ppg", 3)

print(players == original)
