#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PYTHONPATH="${SCRIPT_DIR}/..:${PYTHONPATH}"

echo "Тест 1: справка по командам"
python3 -m bin.music --help

echo "Тест 2: поиск треков по исполнителю"
python3 -m bin.music search --artist "Сергей Лазарев" --data data.json

echo "Тест 3: создание плейлиста"
python3 -m bin.music create --name "Тестовый плейлист"

echo "Тест 4: перемешивание плейлиста"
python3 -m bin.music shuffle --data data.json

echo "Тест 5: добавление трека"
python3 -m bin.music add --title "Тестовая песня" --artist "Тест" --duration 180 --data data.json

echo "Тест 6: удаление трека по индексу"
python3 -m bin.music remove --index 1 --data data.json

echo "Тест 7: удаление трека по названию и исполнителю"
python3 -m bin.music remove --title "По полюшку" --artist "Любовь Успенская" --data data.json

echo "Все тесты завершены!"
