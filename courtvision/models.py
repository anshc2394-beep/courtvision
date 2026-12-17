class Player:
    def __init__(self, name, position, team, ppg, apg, rpg):
        """Create a player and store their basic information and stats."""
        # Validate each per-game stat so only numeric, non-boolean values are accepted.
        # Negative scoring, assist, or rebound values are rejected before the player is created.
        for field, value in [("ppg", ppg), ("apg", apg), ("rpg", rpg)]:
            if not(isinstance(value, (int, float)) and not isinstance(value, bool)) :
                raise ValueError(f"{field} must be a number, got {value!r}")
            
            if value < 0:
                raise ValueError(f"{field} cannot be negative, got {value}")

        # Check text fields for string values and reject strings that contain only whitespace.
        for field, value in [("name", name), ("position", position), ("team", team)]:
            if not(isinstance(value, str)):
                raise ValueError(f"{field} must be a string, got {value!r}")
            if value.strip() == "":
                raise ValueError(f"{field} must not be empty or must not contain only spaces")
        # Store the player's name for display and searching.
        self.name = name
        # Store the position they play.
        self.position = position
        # Store the team name so team calculations can use it.
        self.team = team
        # Store points per game for scoring calculations.
        self.ppg = ppg
        # Store assists per game for player statistics.
        self.apg = apg
        # Store rebounds per game for player statistics.
        self.rpg = rpg

    def __str__(self):
        """Return a readable summary of the player's details."""
        # Combine all the Player fields into one string for display.
        return f"{self.name} | {self.position} | {self.team} | PPG: {self.ppg} | APG: {self.apg} | RPG: {self.rpg}"

    @classmethod
    def from_dict(cls, p):
        """Create a Player object from a dictionary of player data."""

        expected = {"name", "position", "team", "ppg", "apg", "rpg"}
        actual = set(p.keys())

        # Compare dictionary keys with the required player fields and report any mismatch.
        missing = expected - actual
        extra = actual - expected
        if missing:
            raise ValueError(f"missing fields: {sorted(missing)}")
        if extra:
            raise ValueError(f"Extra fields: {sorted(extra)}")
        # Pass each dictionary value into the Player constructor in the correct order.
        return cls(p["name"], p["position"], p["team"], p["ppg"], p["apg"], p["rpg"])

    def to_dict(self):
        """Convert this player object into a dictionary."""
        # Copy every Player field into a dictionary that JSON or other code can use.
        return {"name" : self.name, "position" : self.position, "team" : self.team, "ppg" : self.ppg, "apg" : self.apg, "rpg" : self.rpg}
        