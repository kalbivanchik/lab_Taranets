import pytest
import json
import storage
import mansion


@pytest.fixture(autouse=True)
def reset_mansion_state():
    #Фикстура: сбрасывает состояние игры перед каждым тестом.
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
    #Параметризованный тест сохранения и загрузки разных состояний.
    filepath = tmp_path / "test_save.json"
    #1.Меняем состояние
    mansion.current_room = room
    mansion.clues = clues
    mansion.inventory = inventory
    mansion.visited_rooms = {"hall", room}
    #2.Сохраняем
    storage.save_game(filepath)
    assert filepath.exists()#Проверяем, что файл создался

    #3.Сбрасываем состояние(чтобы проверить, что load его изменит)
    mansion.current_room = "unknown"
    mansion.clues = []
    # 4. Загружаем
    storage.load_game(filepath)
    # 5. Проверяем
    assert mansion.current_room == room
    assert mansion.clues == clues
    assert mansion.inventory == inventory
    assert mansion.visited_rooms == {"hall", room}


def test_load_corrupted_json(tmp_path):
    #Тест: pytest.raises при некорректном файле.
    filepath = tmp_path / "corrupted.json"
    #Записываем битый JSON
    filepath.write_text("{invalid json}", encoding="utf-8")
    #Проверяем, что вызов вызовет ошибку декодирования
    with pytest.raises(json.JSONDecodeError):
        storage.load_game(filepath)


def test_load_missing_file(tmp_path):
    #Тест: ошибка при отсутствии файла.
    filepath = tmp_path / "does_not_exist.json"
    with pytest.raises(FileNotFoundError):
        storage.load_game(filepath)