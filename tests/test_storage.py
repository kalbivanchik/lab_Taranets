import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pytest
import json
import storage
import mansion


@pytest.fixture(autouse=True)
def reset_mansion_state():
    mansion.current_room = "hall"
    mansion.clues = []
    mansion.inventory = []
    mansion.visited_rooms = set()


@pytest.mark.parametrize("room, clues, inventory", [
    ("hall", [], []),
    ("study", ["записка", "часы"], ["ключ"]),
    ("attic", ["сундук"], []),
])
def test_save_and_load(tmp_path, room, clues, inventory):
    # tmp_path возвращает объект Path, приводим к str
    filepath = str(tmp_path / "test_save.json")

    mansion.current_room = room
    mansion.clues = clues
    mansion.inventory = inventory
    mansion.visited_rooms = {"hall", room}

    storage.save_game(filepath)

    mansion.current_room = "unknown"
    mansion.clues = []

    storage.load_game(filepath)

    assert mansion.current_room == room
    assert mansion.clues == clues
    assert mansion.inventory == inventory
    assert mansion.visited_rooms == {"hall", room}


def test_load_corrupted_json(tmp_path):
    filepath = str(tmp_path / "corrupted.json")
    # Записываем битый JSON
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write("{invalid json}")

    with pytest.raises(json.JSONDecodeError):
        storage.load_game(filepath)


def test_load_missing_file(tmp_path):
    filepath = str(tmp_path / "does_not_exist.json")

    with pytest.raises(FileNotFoundError):
        storage.load_game(filepath)