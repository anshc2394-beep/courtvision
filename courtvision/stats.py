
def find_player(players, name):
    """Find and return a player by name, ignoring capitalization."""
    name = name.lower()

    for p in players:
        # Compare the Player object's name with the name the user entered.
        if p.name.lower() == name:
            return p

    return None

def top_scorer(players):
    """Return the player with the highest points per game."""

    if not players:
        return None
    
    highest_player = players[0]
    for p in players:
        # Compare this Player's PPG with the current highest Player.
        if p.ppg > highest_player.ppg:
            highest_player = p

    return highest_player

def team_avg_ppg(players, team):
    """Calculate the average points per game for a team."""
    team = team.lower()
    total_ppg = 0
    players_in_team = 0
    for p in players:
        # Check whether this Player belongs to the requested team.
        if p.team.lower() == team:
            # Add this Player's PPG to the team's running total.
            total_ppg += p.ppg
            players_in_team += 1

    if players_in_team == 0:
        return None
    return round(total_ppg / players_in_team, 2)

def top_n(players, stat, n):
    """Return up to N players ranked by a valid statistic."""
    valid_stats = ["ppg", "rpg", "apg"]
    if stat not in valid_stats:
        raise ValueError(f"Invalid stat. Choose from {valid_stats}.")
    if not players:
        return []
    if n <= 0:
        return []
    
    # Sort Player objects by the chosen stat, then use the name to break ties.
    return sorted(players, key=lambda x: (-getattr(x,stat), x.name))[:n]


def filter_players(players, team=None, min_ppg=None):
    """Return players that match an optional team and minimum PPG."""
    # Keep each Player only when it matches the team and PPG conditions.
    result = [p for p in players if (team is None or team == p.team) and (min_ppg is None or min_ppg <= p.ppg)]
    return result

