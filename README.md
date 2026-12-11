# music_collection

Консольная утилита на Python для управления музыкальной коллекцией и плейлистами. Проект оформлен как устанавливаемый пакет и использует CLI (интерфейс командной строки) на базе библиотеки argparse.

## Requirements:

- Python (версия 3.6 и выше)
- Встроенные библиотеки: argparse, json, random

## Installation:

Для установки пакета выполните команду в корневой папке проекта:

pip install -e .

## Usage

Чтобы запустить программу и посмотреть доступные команды, используйте:
music.py --help

Основные команды программы:

Добавить трек в плейлист: music.py add --title <название> --artist <исполнитель> --duration <секунды> --data <путь к файлу> (Пример: music.py add --title "Медуза" --artist MILADZE --duration 178 --data tests/data.json)

Создать новый плейлист: music.py create --name <название> (Пример: music.py create --name "Мой плейлист")

Поиск треков по исполнителю: music.py search --artist <исполнитель> --data <путь к файлу> (Пример: music.py search --artist "Сергей Лазарев" --data tests/data.json)

Перемешать плейлист: music.py shuffle --data <путь к файлу> (Пример: music.py shuffle --data tests/data.json)

Удалить трек по индексу: music.py remove --index <номер> --data <путь к файлу> (Пример: music.py remove --index 1 --data tests/data.json)

Удалить трек по названию и исполнителю: music.py remove --title <название> --artist <исполнитель> --data <путь к файлу> (Пример: music.py remove --title "По полюшку" --artist "Любовь Успенская" --data tests/data.json)

Примечание для Windows: если команда music.py не работает (например, пакет не установлен), используйте python -m bin.music.

## Tests

Запуск тестового скрипта:

Linux/Mac:
cd tests
chmod +x test_script.sh
./test_script.sh

Windows:
cd tests
.\test_script.bat

## Author

Анастасия Шалыгина
