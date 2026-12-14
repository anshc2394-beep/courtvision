from data import load_players
from stats import filter_players, top_n, top_scorer

players = load_players("players.json")

def test_top_scorer():
    # Arrange
    players = [
        {"name": "Player A", "ppg":20},
        {"name": "Player B", "ppg": 30}
    ]

    result = top_scorer(players)

    assert result["name"] == "Player B"