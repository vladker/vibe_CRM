import os
import argparse
from datetime import datetime


def main():
    parser = argparse.ArgumentParser(description='Объединяет все файлы из папок')
    parser.add_argument('--exclude', nargs='+', help='Исключить папки')
    args = parser.parse_args()

    current_dir = os.getcwd()
    current_date = datetime.now().strftime("%d%m%y")
    output_file = f"project_summary_{current_date}.txt"

    # Исправленная обработка исключений
    exclude_dirs = ['.venv']
    if args.exclude:
        exclude_dirs.extend(args.exclude)

    # Создаем файл для вывода
    with open(output_file, 'w', encoding='utf-8') as output:
        for root, dirs, files in os.walk(current_dir):
            # Удаляем исключенные папки из текущего списка
            for d in dirs[:]:
                if d in exclude_dirs:
                    dirs.remove(d)

            # Обрабатываем файлы
            for f in files:
                file_path = os.path.join(root, f)
                try:
                    with open(file_path, 'r', encoding='utf-8') as file:
                        content = file.read()
                        output.write(f"Путь к файлу: {file_path}\n")
                        output.write(f"Имя файла: {f}\n")
                        output.write(f"---------------------------\n")
                        output.write(content)
                        output.write("\n\n")
                except Exception as e:
                    print(f"Ошибка при обработке файла {file_path}: {e}")

    print(f"Содержимое сохранено в {output_file}")


if __name__ == "__main__":
    main()
