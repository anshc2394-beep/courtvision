from models import Player
from stats import filter_players, top_n, top_scorer


def test_top_scorer():
    # Arrange
    players = [
        Player("Player A", "G", "AAA", 20, 0, 0),
        Player("Player B", "F", "BBB", 30, 0, 0),
    ]

    # Act
    result = top_scorer(players)

    # Assert
    assert result.name == "Player B"