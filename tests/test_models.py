import pytest
from courtvision.models import Player
from courtvision.data import load_players

good = {"name": "A", "position": "G", "team": "LAL", "ppg": 20, "apg": 5, "rpg": 5}

def test_valid_player_builds():
    p = Player.from_dict(good)
    assert p.name == "A"

def test_missing_field_rejected():
    d = dict(good)
    del d["ppg"]
    with pytest.raises(ValueError):
        Player.from_dict(d)

def test_wrong_type_rejected():
    with pytest.raises(ValueError):
        Player("A", "G", "LAL", "twenty", 5, 5)

def test_bool_ppg_rejected():
    with pytest.raises(ValueError):
        Player("A", "G", "LAL", True, 5, 5)

def test_negative_ppg_rejected():
    with pytest.raises(ValueError):
        Player("A", "G", "LAL", -10, 5, 5)

def test_zero_ppg():
    p = Player.from_dict({"name": "A", "position": "G", "team": "LAL", "ppg": 0, "apg": 5, "rpg": 5})
    assert p.ppg == 0

def test_real_file_loads():
    assert len(load_players("data/players.json")) == 6

def test_extra_field_rejected():
    d = dict(good)
    d["age"] = 30
    with pytest.raises(ValueError):
        Player.from_dict(d)

def test_blank_name_rejected():
    with pytest.raises(ValueError):
        Player("   ", "G", "LAL", 20, 5, 5)