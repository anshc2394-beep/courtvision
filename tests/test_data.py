import pytest
import json
from courtvision.data import load_players
from courtvision.exceptions import DataError
from courtvision.models import Player

def test_missing_file(tmp_path):
    file = tmp_path / "test_players.json"
    with pytest.raises(DataError) as exc_info:
        load_players(file)
    assert isinstance(exc_info.value.__cause__, FileNotFoundError)
    assert str(file) in str(exc_info.value)

def test_malformed_json(tmp_path):
    file = tmp_path / "malformed_players.json"
    file.write_text("{invalid}")
    with pytest.raises(DataError) as exc_info:
        load_players(file)
    assert isinstance(exc_info.value.__cause__, json.JSONDecodeError)
    assert str(file) in str(exc_info.value)

def test_empty_file(tmp_path):
    file = tmp_path / "empty.json"
    file.write_text("")
    with pytest.raises(DataError) as exc_info:
        load_players(file)
    assert isinstance(exc_info.value.__cause__, json.JSONDecodeError)
    assert str(file) in str(exc_info.value)

def test_invalid_structure(tmp_path):
    file = tmp_path / "invalid_structure.json"
    file.write_text("{}")
    with pytest.raises(DataError) as exc_info:
        load_players(file)
    assert exc_info.value.__cause__ is None
    assert "dict" in str(exc_info.value) 
    assert str(file) in str(exc_info.value)

def test_empty_list(tmp_path):
    file = tmp_path / "empty_list.json"
    file.write_text("[]")
    assert load_players(file) == []

def test_invalid_first_player(tmp_path):
    file = tmp_path / "invalid_player.json"
    players = [{
        "name":"LeBron James",
        "team":"PHI",
        "position":"F",
        "ppg":-17.4,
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
            }]
    file.write_text(json.dumps(players))
    with pytest.raises(DataError) as exc_info:
        load_players(file)
    assert isinstance(exc_info.value.__cause__, ValueError)
    assert "LeBron James" in str(exc_info.value)
    assert "index 0" in str(exc_info.value)
    assert "ppg" in str(exc_info.value)
    assert str(file) in str(exc_info.value)

def test_invalid_last_player(tmp_path):
    file = tmp_path / "invalid_last_player.json"
    players = [{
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
            "apg":-3.1,
            "rpg":12.7
        }]
    file.write_text(json.dumps(players))
    with pytest.raises(DataError) as exc_info:
        load_players(file)
    assert isinstance(exc_info.value.__cause__, ValueError)
    assert "index 2" in str(exc_info.value)
    assert "apg" in str(exc_info.value)
    assert "Victor Wembanyama" in str(exc_info.value)
    assert str(file) in str(exc_info.value)

def test_missing_player_name(tmp_path):
    file = tmp_path / "missing_name.json"
    players = [{
            "team":"PHI",
            "position":"F",
            "ppg":17.4,
            "apg":6.8,
            "rpg":6.9
        }]
    file.write_text(json.dumps(players))
    with pytest.raises(DataError) as exc_info:
        load_players(file)
    assert isinstance(exc_info.value.__cause__, ValueError)
    assert "Unknown" in str(exc_info.value)
    assert "index 0" in str(exc_info.value)
    assert "missing fields" in str(exc_info.value)
    assert str(file) in str(exc_info.value)

def test_nonDict_record(tmp_path):
    file = tmp_path / "non_dict.json"
    players = [12]
    file.write_text(json.dumps(players))
    with pytest.raises(DataError) as exc_info:
        load_players(file)
    assert exc_info.value.__cause__ is None
    assert "index 0" in str(exc_info.value)
    assert "int" in str(exc_info.value)
    assert str(file) in str(exc_info.value)

def test_valid_players(tmp_path):
    file = tmp_path / "valid.json"
    players = [{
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
        }]
    file.write_text(json.dumps(players))
    result = load_players(file)
    assert len(result) == 2
    for i in result:
        assert isinstance(i, Player)
    assert result[0].name == "LeBron James"
    assert result[1].name == "Tyrese Maxey"
    assert result[0].ppg == 17.4
    assert result[1].ppg == 25.3