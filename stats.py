
def find_player(players, name):
    name = name.lower()

    for p in players:
        if p["name"].lower() == name:
            return p

    return None

def top_scorer(players):

    if not players:
        return None
    
    highest_player = players[0]
    for p in players:
        if p["ppg"] > highest_player["ppg"]:
            highest_player = p

    return highest_player

def team_avg_ppg(players, team):
    team = team.lower()
    total_ppg = 0
    players_in_team = 0
    for p in players:
        if p["team"].lower() == team:
            total_ppg += p["ppg"]
            players_in_team += 1

    if players_in_team == 0:
        return None
    return round(total_ppg / players_in_team, 2)