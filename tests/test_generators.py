import pytest
import mansion


@pytest.fixture(autouse=True)
def setup_clues():
    #Фикстура: сбрасывает список улик перед каждым тестом.
    mansion.clues = []


@pytest.mark.parametrize("collected, expected_unfound", [
    ([], mansion.ALL_CLUES), #Если ничего не собрано, все улики не найдены
    (["старый дневник"], [c for c in mansion.ALL_CLUES if c != "старый дневник"]),
    (mansion.ALL_CLUES, []),#Если собрано всё, список не найденных пуст
])
def test_unfound_clues_generator(collected, expected_unfound):
    #Параметризованный тест генератора не найденных улик.
    mansion.clues = collected
    #Преобразуем генератор в список для сравнения
    result = list(mansion.generate_unfound_clues())
    assert result == expected_unfound
    for clue in collected:
        assert clue not in result


@pytest.mark.parametrize("collected, expected_rooms", [
    ([], ["library", "study", "bedroom", "basement", "attic"]),
    (["старый дневник", "странная записка"], ["bedroom", "basement", "attic"]),
    (mansion.ALL_CLUES, []),
])
def test_suspicious_rooms_generator(collected, expected_rooms):
    #Параметризованный тест генератора подозрительных комнат.
    mansion.clues = collected
    result = list(mansion.generate_suspicious_rooms())
    assert result == expected_rooms


def test_clue_descriptions_generator():
    #Тест генератора f-strings описаний.
    mansion.clues = ["часы", "записка"]
    result = list(mansion.generate_clue_descriptions())
    assert result == ["Улика: часы", "Улика: записка"]