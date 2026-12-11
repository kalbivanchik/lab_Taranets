import random

SEED_VALUE = 42
random.seed(SEED_VALUE)
#Словари и множества
ROOM_DESCRIPTIONS = {
    "hall": "Холл: пыльный вестибюль.",
    "library": "Библиотека: стеллажи до потолка.",
    "study": "Кабинет: массивный стол.",
    "bedroom": "Спальня: смятая кровать.",
    "basement": "Подвал: сырость и паутина.",
    "attic": "Чердак: старые сундуки.",
    "exit": "Выход: тяжёлая дубовая дверь."
}
ROOM_MOVES = {
    "hall": {"north": "library", "east": "study"},
    "library": {"south": "hall"},
    "study": {"west": "hall", "north": "bedroom", "east": "basement", "door": "exit"},
    "bedroom": {"south": "study", "north": "attic"},
    "basement": {"west": "study"},
    "attic": {"south": "bedroom"},
    "exit": {"in": "study"}
}
#Маппинг: в какой комнате какая улика спрятана
ROOM_CLUES = {
    "library": "старый дневник",
    "study": "странная записка",
    "bedroom": "пуговица",
    "basement": "сломанные часы",
    "attic": "старый сундук"
}
#Мастер-список ВСЕХ возможных улик в игре
ALL_CLUES = list(ROOM_CLUES.values())
#Переменные состояния
visited_rooms = set()
clues = []#Список собранных улик
inventory = []#Инвентарь игрока(например, ["ключ"])
current_room = "hall"
game_running = True
#Базовые функции
def describe(room):
    return ROOM_DESCRIPTIONS.get(room, "Неизвестная комната.")

def move(room, direction):
    if room in ROOM_MOVES:
        return ROOM_MOVES[room].get(direction, room)
    return room

def random_event():
    events = ["Скрип половиц раздался за спиной...", "Где-то хлопнула дверь!", "Вы заметили найденное письмо на полу."]
    return random.choice(events)

def add_clue(clues_list, c):
    clues_list.append(c)
    return clues_list

def count_clues(clues_list):
    return len(clues_list)

#Генераторы
def generate_collected_clues():
    #Генератор: проходит по списку собранных улик.
    return (c for c in clues)

def generate_unfound_clues():
    #Генератор с условием: возвращает улики, которых НЕТ в списке собранных.
    return (c for c in ALL_CLUES if c not in clues)

def generate_suspicious_rooms():
    #Генератор с полным условием: комнаты, где есть улика, но она еще не собрана.
    return (room for room, clue in ROOM_CLUES.items() if clue not in clues)

def generate_clue_descriptions():
    #Генератор строк-описаний с f-strings.
    return (f"Улика: {c}" for c in clues)

def get_long_clues(clues_list):
    """Генератор: возвращает улики длиннее 5 символов."""
    return (c for c in clues_list if len(c) > 5)

def format_clues(clues_list):
    """Генератор: форматирует улики с префиксом."""
    return (f"Улика: {c}" for c in clues_list)