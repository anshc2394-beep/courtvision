players = [
    {
        "name":"LeBron James",
        "team":"PHI",
        "position":"F",
        "ppg":17.4,
        "apg":6.8,
        "rpg":6.9
    },

    {
            "name":"Tyrese Maxey",
            "team":"PHI",
            "position":"G",
            "ppg":25.3,
            "apg":5.7,
            "rpg":3.2
        },

    {
            "name":"Victor Wembanyama",
            "team":"SA",
            "position":"F",
            "ppg":30.4,
            "apg":3.1,
            "rpg":12.7
        },
    {
            "name":"Stephon Castle",
            "team":"SA",
            "position":"G",
            "ppg":17.2,
            "apg":6.5,
            "rpg":5.3
        },

    {
            "name":"Dylan Harper",
            "team":"SA",
            "position":"G",
            "ppg":18.1,
            "apg":4.4,
            "rpg":5.3
        },

    {
            "name":"Jalen Brunson",
            "team":"NY",
            "position":"G",
            "ppg":26.2,
            "apg":6.0,
            "rpg":3.1,
        }
]

def print_players(players):
    for p in players:
        print(f"{p["name"]} | {p["position"]} | {p["team"]} | PPG: {p["ppg"]} | APG: {p["apg"]} | RPG: {p["rpg"]}")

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

def main():
    while True:
        print("==========================")
        print("     COURTVISION NBA      ")
        print("==========================")
        print("1. List all players")
        print("2. Search for a player")
        print("3. View top scorer")
        print("4. View team average PPG")
        print("5. Quit")
        print("")
        choice = input("Enter your choice:").strip()
        if choice == "1":
            print_players(players)
        elif choice == "2":
            name = input("Enter the player's name you would like to search for:").strip()
            result = find_player(players, name)
            if result is None:
                print("Invalid Player")
            else: 
                print(result)
        elif choice == "3":
            result = top_scorer(players)

            if result is None:
                print("No players available.")
            else:
                print(result)
        elif choice == "4":
            team = input("Enter the team name you would like to calculate average PPG for:").strip()
            team_result = team_avg_ppg(players, team)
            if team_result is None:
                print("Invalid Team")
            else:
                print(team_result)
        elif choice == "5":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()