import os
import task_finder
def main():
    start_dir = "."
    print(f"Сканирование проекта в поисках карт особняка (JSON)")
    print("-" * 60)
    files_generator = task_finder._json_files(start_dir)
    found_any = False
    for filepath in files_generator:
        found_any = True
        print(f"\n[Найден файл]: {filepath}")
        task_finder.print_json_as_table(filepath)
    if not found_any:
        print("JSON файлы не найдены. Создайте тестовый файл")
if __name__ == "__main__":
    main()