import argparse
import shutil
import sys
from pathlib import Path

def parse_arguments():
    parser = argparse.ArgumentParser(description="Рекурсивне копіювання та сортування файлів за розширенням.")
    parser.add_argument("source", type=Path, help="Шлях до вихідної директорії")
    parser.add_argument("output", nargs="?", type=Path, default=Path("dist"), help="Шлях до директорії призначення (за замовчуванням: dist)")
    return parser.parse_args()

def copy_file(file_path: Path, output_folder: Path):
    try:
        # Отримуємо розширення файлу (без крапки). Якщо розширення немає — 'no_extension'
        extension = file_path.suffix[1:]
        if not extension:
            extension = "no_extension"

        # Створюємо шлях до цільової папки
        target_dir = output_folder / extension
        
        # Створюємо папку, якщо вона не існує
        target_dir.mkdir(parents=True, exist_ok=True)
        
        # Формуємо кінцевий шлях файлу
        destination_file = target_dir / file_path.name

        # Копіюємо файл до цільової папки
        shutil.copy2(file_path, destination_file)
        print(f"[OK] Скопійовано: {file_path} -> {destination_file}")

    except PermissionError:
        print(f"[ERROR] Помилка доступу при копіюванні файлу: {file_path}")
    except OSError as e:
        print(f"[ERROR] Помилка ОС при копіюванні {file_path}: {e}")

def read_folder_recursive(path: Path, output_folder: Path):
    try:
        # Перевірка, чи існує вихідна папка
        if not path.exists():
            print(f"[ERROR] Вихідна директорія не існує: {path}")
            return

        # Перебираємо всі елементи в директорії
        for item in path.iterdir():
            if item.is_dir():
                # Якщо це директорія — рекурсивний виклик
                read_folder_recursive(item, output_folder)
            elif item.is_file():
                # Якщо це файл — копіюємо його
                copy_file(item, output_folder)

    except PermissionError:
        print(f"[ERROR] Немає прав доступу до директорії: {path}")
    except OSError as e:
        print(f"[ERROR] Помилка при читанні директорії {path}: {e}")

def main():
    args = parse_arguments()
    
    source_path = args.source
    output_path = args.output

    print("-" * 100)
    print(f"Початок роботи...")
    print(f"Вихідна папка: {source_path}")
    print(f"Папка призначення: {output_path}")
    print("-" * 100)

    read_folder_recursive(source_path, output_path)

    print("-" * 100)
    print("Роботу завершено.")

if __name__ == "__main__":
    main()