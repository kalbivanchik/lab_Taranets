import json
import mansion


def save_game(filename="mansion_save.json"):
    data = {
        "current_room": mansion.current_room,
        "clues": mansion.clues,
        "inventory": mansion.inventory,
        "visited_rooms": list(mansion.visited_rooms)
    }
    # Принудительно приводим к строке на случай, если передан объект Path
    with open(str(filename), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def load_game(filename="mansion_save.json"):
    # Принудительно приводим к строке
    with open(str(filename), 'r', encoding='utf-8') as f:
        data = json.load(f)

    if "current_room" not in data or "clues" not in data:
        raise ValueError("Некорректный формат файла сохранения")

    mansion.current_room = data["current_room"]
    mansion.clues = data["clues"]
    mansion.inventory = data.get("inventory", [])
    mansion.visited_rooms = set(data.get("visited_rooms", []))