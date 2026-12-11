import json
import mansion

def save_game(filename="mansion_save.json"):
    #Сохраняет текущее состояние игры в JSON-файл.
    #Формируем словарь с нужными данными
    data = {
        "current_room": mansion.current_room,
        "clues": mansion.clues,
        "inventory": mansion.inventory,
        "visited_rooms": list(mansion.visited_rooms)#set конвертируем в list для JSON
    }
    #Открываем файл и записываем
    with open(filename, 'w', encoding='utf-8') as f:
        #ensure_ascii=False нужен для сохранения русских букв
        #indent=4 делает файл читаемым
        json.dump(data, f, ensure_ascii=False, indent=4)


def load_game(filename="mansion_save.json"):
    #Загружает состояние игры из JSON-файла.
    #Открываем файл. Если его нет - возникнет FileNotFoundError
    with open(filename, 'r', encoding='utf-8') as f:
        #Читаем JSON. Если он битый - возникнет json.JSONDecodeError
        data = json.load(f)

    #Валидация: проверяем, что в словаре есть нужные ключи
    if "current_room" not in data or "clues" not in data:
        raise ValueError("Некорректный формат файла сохранения")

    #Обновляем глобальные переменные в модуле mansion
    mansion.current_room = data["current_room"]
    mansion.clues = data["clues"]
    mansion.inventory = data.get("inventory", [])  #Если инвентаря нет в файле (старый сейв), берем пустой список
    mansion.visited_rooms = set(data.get("visited_rooms", []))  #list из JSON конвертируем обратно в set