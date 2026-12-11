#!/usr/bin/env python3

"""
Модуль artist.py: Класс Artist (имя, список треков)
"""

from .track import Track
from .constants import MAX_NAME_LENGTH

class Artist:
    """
    Представляет музыкального исполнителя.
    Хранит защищенные переменные имени и списка треков.
    """
    def __init__(self, name: str):
        """
        Инициализирует музыкального исполнителя.

        :param name: Имя исполнителя
        :return: Ничего не возвращает, инициализирует объект
        """
        self._name = None
        self._tracks = []
        self.name = name

    @property
    def name(self):
        """
        Возвращает имя исполнителя

        :return: Имя исполнителя
        """
        return self._name
    @name.setter
    def name(self, value: str):
        """
        Устанавливает имя исполнителя с валидацией

        :param value: Новое имя исполнителя
        :return: Ничего не возвращает, обновляет данные
        """
        if not value or not isinstance(value, str):
            raise ValueError("Имя исполнителя не может быть пустым!")
        if len(value) > MAX_NAME_LENGTH:
            raise ValueError(f"Имя исполнителя не может быть длиннее {MAX_NAME_LENGTH} символов!")
        self._name = value

    @property
    def tracks(self):
        """
        Возвращает копию списка треков исполнителя, чтобы защитить данные от внешних изменений

        :return: Копия списка треков
        """
        return self._tracks.copy()

    def add_track(self, track: Track):
        """
        Добавляет трек в коллекцию исполнителя

        :param track: Объект класса Track
        :return: Ничего не возвращает, добавляет трек в список
        """
        if not isinstance(track, Track):
            raise TypeError("Можно добавлять только объекты класса Track!")
        self._tracks.append(track)

    def remove_track(self, track: Track) -> bool:
        """
        Удаляет трек из коллекции исполнителя

        :param track: Объект класса Track для удаления
        :return: True, если трек был удалён, иначе False
        """
        try:
            self._tracks.remove(track)
            return True
        except ValueError:
            return False

    def get_tracks_count(self):
        """
        Возвращает количество треков исполнителя

        :return: Количество треков
        """
        return len(self._tracks)

    def __str__(self):
        """
        Возвращает строковое представление исполнителя

        :return: Строка в формате "Исполнитель: Имя (Треков: N)"
        """
        return f"Исполнитель: {self._name} (треков: {self.get_tracks_count()})"

    def __repr__(self):
        """
        Возвращает официальное строковое представление исполнителя

        :return: Строка для отладки
        """
        return f"Artist('{self._name}')"

if __name__ == "__main__":
    pass
