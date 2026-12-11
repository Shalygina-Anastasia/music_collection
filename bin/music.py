#!/usr/bin/env python3

"""
Главный скрипт программы "Музыкальная коллекция".
Запуск: music <команда> [аргументы]
"""

import argparse
from music_collection.cli import *


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        prog = 'music.py',
        description= 'Программа для управления музыкальной коллекцией и плейлистами',
        epilog = 'Спасибо за использование!'
    )
    subparsers = parser.add_subparsers(dest='command', help="Доступные команды")
    parser_add = subparsers.add_parser("add", help ="Добавить трек в плейлист")
    parser_add.add_argument(
        "--title",
        type= str,
        required= True,
        help = 'Название трека'
    )
    parser_add.add_argument(
        "--artist",
        type= str,
        required= True,
        help = 'Имя исполнителя'
    )
    parser_add.add_argument(
        "--duration",
        type= int,
        required= True,
        help = 'Длительность трека в секундах'
    )
    parser_add.add_argument(
        "--data",
        type= str,
        required= True,
        help = 'Путь к файлу data.json'
    )
    parser_create = subparsers.add_parser("create", help ='Создать новый плейлист')
    parser_create.add_argument(
        "--name",
        type= str,
        required= True,
        help = 'Название плейлиста'
    )
    parser_search = subparsers.add_parser('search', help = 'Поиск треков по исполнителю')
    parser_search.add_argument(
        '--artist',
        type= str,
        required= True,
        help = 'Имя исполнителя для поиска'
    )
    parser_search.add_argument(
        '--data',
        type= str,
        required= True,
        help = 'Путь к файлу data.json'
    )
    parser_shuffle = subparsers.add_parser("shuffle", help = "Перемешать плейлист")
    parser_shuffle.add_argument(
        "--data",
        type= str,
        required= True,
        help = "Путь к файлу data.json"
    )
    parser_remove = subparsers.add_parser("remove", help = 'Удалить трек из плейлиста')
    parser_remove.add_argument(
        '--index',
        type= int,
        help = "Индекс трека для удаления (начинается с 1)"
    )
    parser_remove.add_argument(
        '--title',
        type= str,
        help = 'Название трека для удаления'
    )
    parser_remove.add_argument(
        '--artist',
        type= str,
        help = 'Имя исполнителя трека для удаления'
    )
    parser_remove.add_argument(
        "--data",
        type= str,
        required= True,
        help = 'Путь к файлу data.json'
    )

    args = parser.parse_args()

    if args.command == "add":
        cmd_add_track(args)
    elif args.command == "create":
        cmd_create_playlist(args)
    elif args.command == "search":
        cmd_search(args)
    elif args.command == "shuffle":
        cmd_shuffle(args)
    elif args.command == "remove":
        cmd_remove(args)
    else:
        parser.print_help()

