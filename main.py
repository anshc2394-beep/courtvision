from data import load_players
import json
from stats import find_player, top_scorer, team_avg_ppg, top_n, filter_players
# Import Player here even though this menu works with Player objects from other functions.
from models import Player


def print_players(players):
    """Print each player in a supplied list."""
    # Player objects are printable because models.py gives Player a __str__ method.
    for p in players:
        print(p)

def main():
    """Run the CourtVision menu and handle the user's choices."""
    try:
        players = load_players("players.json")
    except FileNotFoundError:
        print("Error: players.json file not found.")
        return  
    except json.JSONDecodeError:
        print("Error: players.json file is not a valid JSON.")
        return
    while True:
        print("==========================")
        print("     COURTVISION NBA      ")
        print("==========================")
        print("1. List all players")
        print("2. Search for a player")
        print("3. View top scorer")
        print("4. View team average PPG")
        print("5. View leaderboard")
        print("6. Filter players")
        print("7. Quit")
        print("")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print_players(players)

        elif choice == "2":
            while True:
                name = input("Enter player name (or 'back'): ").strip()

                if name.lower() == "back":
                    break

                result = find_player(players, name)

                if result is None:
                    print("Invalid Player. Try again.")
                else:
                    print(result)
                    break

        elif choice == "3":
            result = top_scorer(players)

            if result is None:
                print("No players available.")
            else:
                print(result)

        elif choice == "4":
            while True:
                team = input("Enter team name (or 'back'): ").strip()

                if team.lower() == "back":
                    break

                team_result = team_avg_ppg(players, team)

                if team_result is None:
                    print("Invalid Team. Try again.")
                else:
                    print(team_result)
                    break
        elif choice == "5":
            while True:
                stat = input("Enter statistic (ppg, apg, rpg) or 'back':").strip().lower()
                if stat == "back":
                    break
                num = input("Enter number of top players to display: ").strip()
                try:
                    num = int(num)
                    result = top_n(players, stat, num)
                except ValueError as e:
                    print(e)
                    continue
                if not result:
                    print("No players available.")
                print(f"===== {stat.upper()} LEADERBOARD =====")
                for rank, p in enumerate(result, start=1):
                   # Read the player's name and selected stat from the Player object.
                   print(f"{rank}. {p.name} — {getattr(p, stat)}")
                break
        elif choice == "6":
            while True:
                team = input("Enter team (leave blank for any or 'back':)").strip().upper()
                if team == "BACK":
                    break
                if team == "":
                    team = None
                ppg = input("Enter minimum PPG (leave blank for any, or 'back':").strip()
                if ppg.lower() == "back":
                    break
                if ppg == "":
                    ppg = None
                else:
                    try:
                        ppg = float(ppg)
                    except ValueError:
                        print("Invalid input. Please enter a valid number.")
                        continue
                result = filter_players(players, team, ppg)
                if not result:
                    print("No matching players found")
                else: 
                    print_players(result)
                break
                
        elif choice == "7":
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()


