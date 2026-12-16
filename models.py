class Player:
    def __init__(self, name, position, team, ppg, apg, rpg):
        self.name = name
        self.position = position
        self.team = team
        self.ppg = ppg
        self.apg = apg
        self.rpg = rpg

    def __str__(self):
        return f"{self.name} | {self.position} | {self.team} | PPG: {self.ppg} | APG: {self.apg} | RPG: {self.rpg}"

    @classmethod
    def from_dict(cls, p):
        return cls(p["name"], p["position"], p["team"], p["ppg"], p["apg"], p["rpg"])

    def to_dict(self):
        return {"name" : self.name, "position" : self.position, "team" : self.team, "ppg" : self.ppg, "apg" : self.apg, "rpg" : self.rpg}
        