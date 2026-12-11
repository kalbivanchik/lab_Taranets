import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pytest
import mansion


@pytest.fixture(autouse=True)
def setup_clues():
    """Сбрасывает список улик перед каждым тестом."""
    mansion.clues = []


# ВАЖНО: чтобы избежать ошибок параметризации со списками,
# мы используем строковое представление или кортежи для аргументов.
@pytest.mark.parametrize("collected, expected_unfound_len", [
    ([], 5),  # Если ничего не собрано, не найдено 5 улик
    (["старый дневник"], 4),  # Если нашли 1, осталось 4
    (["старый дневник", "пуговица"], 3),
])
def test_unfound_clues_generator(collected, expected_unfound_len):
    """Тест генератора не найденных улик."""
    mansion.clues = collected
    # Преобразуем генератор в список
    result = list(mansion.generate_unfound_clues())

    # Проверяем длину
    assert len(result) == expected_unfound_len

    # Проверяем, что собранных улик НЕТ в списке ненайденных
    for clue in collected:
        assert clue not in result


@pytest.mark.parametrize("collected, expected_rooms_len", [
    ([], 5),  # Подозрительных комнат 5
    (["старый дневник", "странная записка"], 3),  # Осталось 3
    (mansion.ALL_CLUES, 0),  # Если всё собрано, подозрительных нет
])
def test_suspicious_rooms_generator(collected, expected_rooms_len):
    """Тест генератора подозрительных комнат."""
    mansion.clues = list(collected)  # гарантируем, что это список
    result = list(mansion.generate_suspicious_rooms())

    assert len(result) == expected_rooms_len


def test_clue_descriptions_generator():
    """Тест генератора f-strings."""
    mansion.clues = ["часы", "записка"]
    result = list(mansion.generate_clue_descriptions())
    # Проверяем точное совпадение
    assert result == ["Улика: часы", "Улика: записка"]