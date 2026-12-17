# Bring in Player so test data can use the same objects as the real app.
from courtvision.models import Player
from courtvision.stats import top_scorer


def test_top_scorer():
    """Verify that the top-scorer function chooses the highest PPG."""
    # Arrange
    players = [
        # Create test Player objects with the name, position, team, and stats.
        Player("Player A", "G", "AAA", 20, 0, 0),
        Player("Player B", "F", "BBB", 30, 0, 0),
    ]

    # Act
    result = top_scorer(players)

    # Assert
    # Check the name attribute stored on the returned Player object.
    assert result.name == "Player B"