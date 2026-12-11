@echo off
chcp 65001 >nul

cd /d "%~dp0\.."

echo Тест 1: справка по командам
python -m bin.music --help

echo Тест 2: поиск треков по исполнителю
python -m bin.music search --artist "Сергей Лазарев" --data tests/data.json

echo Тест 3: создание плейлиста
python -m bin.music create --name "Тестовый плейлист"

echo Тест 4: перемешивание плейлиста
python -m bin.music shuffle --data tests/data.json

echo Тест 5: добавление трека
python -m bin.music add --title "Тестовая песня" --artist "Тест" --duration 180 --data tests/data.json

echo Тест 6: удаление трека по индексу
python -m bin.music remove --index 1 --data tests/data.json

echo Тест 7: удаление трека по названию и исполнителю
python -m bin.music remove --title "По полюшку" --artist "Любовь Успенская" --data tests/data.json

echo Все тесты завершены!
pause
