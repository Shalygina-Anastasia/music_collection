#!/usr/bin/env python3

"""
Модуль playlist.py: Класс Playlist, управление плейлистами
"""

import random
from .track import Track
from .constants import MIN_PLAYLIST_LENGTH, MAX_PLAYLIST_LENGTH, MAX_NAME_LENGTH

class Playlist:
    """
    Представляет плейлист - упорядоченный набор треков.
    Хранит защищенные переменные названия и списка треков
    """
    def __init__(self, name: str):
        """
        Инициализирует плейлист

        :param name: Название плейлиста
        :return: Ничего не возвращает, инициализирует объект
        """
        self._name = None
        self._tracks = []
        self.name = name

    @property
    def name(self):
        """
        Возвращает название плейлиста

        :return: Название плейлиста
        """
        return self._name
    @name.setter
    def name(self, value: str):
        """
        Устанавливает название плейлиста с валидацией

        :param value: Новое название плейлиста
        :return: Ничего не возвращает, обновляет данные
        """
        if not value or not isinstance(value, str):
            raise ValueError("Название плейлиста не может быть пустым!")
        if len(value) > MAX_NAME_LENGTH:
            raise ValueError(f"Название плейлиста не может превышать {MAX_NAME_LENGTH} символов!")
        self._name = value

    @property
    def tracks(self):
        """
        Возвращает копию списка треков плейлиста, чтобы защитить данные от внешних изменений.

        :return: Копия списка треков
        """
        return self._tracks.copy()

    def add_track(self, track: Track):
        """
        Добавляет трек в плейлист

        :param track: Объект класса Track
        :return: Ничего не возвращает, добавляет трек в список
        """
        if not isinstance(track, Track):
            raise TypeError("Можно добавлять только объекты класса Track!")
        if len(self._tracks) >= MAX_PLAYLIST_LENGTH:
            raise ValueError(f"Плейлист не может содержать больше {MAX_PLAYLIST_LENGTH} треков!")
        self._tracks.append(track)

    def remove_track(self, track: Track) ->bool:
        """
        Удаляет трек из плейлиста по объекту Track

        :param track: Объект класса Track для удаления
        :return: True, если трек был удалён, иначе False
        """
        try:
            self._tracks.remove(track)
            return True
        except ValueError:
            return False

    def remove_track_by_index(self, index: int) -> bool:
        """
        Удаляет трек из плейлиста по индексу

        :param index: Индекс трека (начинается с 1)
        :return: True, если трек был удалён, иначе False
        """
        if 1 <= index <= len(self._tracks):
            self._tracks.pop(index - 1)
            return True
        return False

    def search_by_artist(self, artist_name):
        """
        Ищет все треки указанного исполнителя в плейлисте

        :param artist_name: Имя исполнителя для поиска
        :return: Список найденных треков
        """
        found_tracks = []
        for track in self._tracks:
            if track.artist.lower() == artist_name.lower():
                found_tracks.append(track)
        return found_tracks

    def shuffle(self):
        """
        Перемешивает треки в плейлисте в случайном порядке

        :return: Ничего не возвращает, перемешивает список
        """
        if len(self._tracks) < MIN_PLAYLIST_LENGTH:
            raise ValueError(f"Плейлист должен содержать хотя бы {MIN_PLAYLIST_LENGTH} треков для перемешивания!")
        random.shuffle(self._tracks)

    def get_track_count(self):
        """
        Возвращает количество треков в плейлисте

        :return: Количество треков
        """
        return len(self._tracks)

    def __str__(self):
        """
        Возвращает строковое представление плейлиста

        :return: Строка в формате "Плейлист 'Название' (треков: N)"
        """
        return f"Плейлист '{self._name}' (треков: {self.get_track_count()})"

    def __repr__(self):
        """
        Возвращает официальное строковое представление плейлиста

        :return: Строка для отладки
        """
        return f"Playlist('{self._name}')"

if __name__ == '__main__':
    pass
