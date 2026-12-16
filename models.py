class Player:
    def __init__(self, name, team, position, ppg, apg, rpg):
        self.name = name
        self.team = team
        self.position = position
        self.ppg = ppg
        self.apg = apg
        self.rpg = rpg

    def __str__(self):
        return f"{self.name} | {self.position} | {self.team} | PPG: {self.ppg} | APG: {self.apg} | RPG: {self.rpg}"

    @classmethod
    def from_dict(cls, p):
        return cls(p["name"], p["team"], p["position"], p["ppg"], p["apg"], p["rpg"])
