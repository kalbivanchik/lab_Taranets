import random
import mansion
import storage

def show_help():
    print("-" * 45)
    print("Доступные команды:")
    print("  help          - показать это сообщение")
    print("  look          - осмотреть комнату")
    print("  go <напр>     - перейти (north/south/east/west)")
    print("  door          - войти в дверь (в кабинете)")
    print("  take key      - взять ключ (в кабинете)")
    print("  clues         - показать собранные улики (генератор)")
    print("  unfound       - показать НЕ найденные улики (генератор)")
    print("  suspicious    - показать подозрительные комнаты (генератор)")
    print("  descriptions  - красивые описания улик (f-strings)")
    print("  save / load   - сохранить / загрузить игру")
    print("  exit          - выйти")
    print("-" * 45)


def handle_look():
    print(mansion.describe(mansion.current_room))
    #Проверяем, есть ли в комнате улика и не собрана ли она
    if mansion.current_room in mansion.ROOM_CLUES:
        clue = mansion.ROOM_CLUES[mansion.current_room]
        if clue not in mansion.clues:
            mansion.add_clue(mansion.clues, clue)
            print(f"Вы нашли улику: {clue}! (+1 улика)")
        else:
            print("Здесь больше нет ничего интересного.")
    else:
        print("Вы ничего не нашли.")

    mansion.visited_rooms.add(mansion.current_room)


def handle_move(direction):
    new_room = mansion.move(mansion.current_room, direction)
    if new_room == mansion.current_room:
        print("Туда идти нельзя.")
        return

    mansion.current_room = new_room
    print(f"Вы перешли в: {mansion.current_room}.")
    print(f"Событие: {mansion.random_event()}")


def handle_take_key():
    if mansion.current_room == "study":
        if "ключ" not in mansion.inventory:
            mansion.inventory.append("ключ")
            print("Вы взяли ключ!")
        else:
            print("Ключ уже у вас.")
    else:
        print("Здесь нет ключа.")


def handle_exit():
    if mansion.current_room == "exit" and "ключ" in mansion.inventory:
        print("\nВы выбрались из особняка! Победа!")
        mansion.game_running = False
    else:
        print("Здесь нет выхода, или он заперт.")


#запуск
print("Добро пожаловать в Таинственный особняк!")
print("Введите 'help' для списка команд.")
while mansion.game_running:
    print(f"\n[Комната: {mansion.current_room}]")
    user_input = input("> ").strip().lower()
    if user_input == "help":
        show_help()
    elif user_input == "look":
        handle_look()
    elif user_input.startswith("go "):
        handle_move(user_input[3:].strip())
    elif user_input == "door":
        if mansion.current_room == "study":
            handle_move("door")
        else:
            print("Здесь нет двери.")
    elif user_input == "take key":
        handle_take_key()
    #Команды для генераторов и файлов
    elif user_input == "clues":
        print("Собранные улики:", list(mansion.generate_collected_clues()))
    elif user_input == "unfound":
        print("Ещё не найденные улики:", list(mansion.generate_unfound_clues()))
    elif user_input == "suspicious":
        print("Подозрительные комнаты:", list(mansion.generate_suspicious_rooms()))
    elif user_input == "descriptions":
        print("\n".join(mansion.generate_clue_descriptions()))
    elif user_input == "save":
        storage.save_game()
        print("Игра сохранена в mansion_save.json")
    elif user_input == "load":
        try:
            storage.load_game()
            print("Игра успешно загружена!")
        except FileNotFoundError:
            print("Ошибка: Файл сохранения не найден.")
        except Exception as e:
            print(f"Ошибка загрузки: {e}")
    elif user_input == "exit":
        handle_exit()
    else:
        print("Неизвестная команда.")