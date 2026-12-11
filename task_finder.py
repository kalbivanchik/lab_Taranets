import os
import json

def find_json_files(directory):
    try:
        with os.scandir(directory) as entries:
            for entry in entries:
                if entry.is_dir(follow_symlinks=False):
                    yield from find_json_files(entry.path)
                elif entry.is_file() and entry.name.lower().endswith(".json"):
                    yield entry.path
    except PermissionError:
        pass

def print_json_as_table(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list) or not data:
            print(f"    [Файл пуст или имеет неверную структуру]")
            return
        headers = list(data[0].keys())
        col_widths = [len(str(h)) for h in headers]
        for row in data:
            for i, header in enumerate(headers):
                val_str = str(row.get(header, ""))
                if len(val_str) > col_widths[i]:
                    col_widths[i] = len(val_str)
        line_separator = "+" + "+".join("-" * (w + 2) for w in col_widths) + "+"
        print(line_separator)
        header_row = "|" + "+".join(f"{h:<{col_widths[i]}}" for i, h in enumerate(headers)) + "|"
        print(header_row)
        print(line_separator)
        for row in data:
            row_str = "|" + "|".join(f" {str(row.get(h, "")):<{col_widths[i]}" for i, h in enumerate(headers) + "|")
            print(row_str)
        print(line_separator)
    except json.JSONDecodeError:
        print(f"    [Ошибка: файл содержит невалидный JSON]")
    except Exception as e:
        print(f"    [Ошибка при чтении: {e}]")