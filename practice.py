player = {
    "name": "Tatum",
    "team": "BOS",
    "ppg": 28,
    "rpg": 8.2,
    "apg": 4.9
}

#Prints keys

print(player.keys())

# Prints values
for k in player:
    print(player.get(k))

# Prints both

for key, value in player.items():
    print(key, value)