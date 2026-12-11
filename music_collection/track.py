#!/usr/bin/env python3

"""
Модуль track.py: класс Track (название, исполнитель, длительность)
"""

from .constants import MIN_DURATION, MAX_DURATION, MAX_NAME_LENGTH, SECOND_IN_MINUTE

class Track:
    """
    Представляет музыкальный трек.
    Хранит защищенные переменные названия, исполнителя и длительности.
    """

    def __init__(self, title:str, artist:str, duration:int):
        """
        Инициализирует музыкальный трек

        :param title: Название трека
        :param artist: Имя исполнителя
        :param duration: Длительность трека в секундах
        :return: Ничего не возвращает, инициализирует объект
        """
        self._title = None
        self._artist = None
        self._duration = None
        self.title = title
        self.artist = artist
        self.duration = duration

    @property
    def title(self):
        """
        Возвращает название трека.

        :return: Название трека
        """
        return self._title
    @title.setter
    def title(self, value:str):
        """
        Устанавливает название трека с валидацией

        :param value: Новое название трека
        :return: Ничего не возвращает, обновляет данные
        """
        if not value or not isinstance(value, str):
            raise ValueError("Название трека не может быть пустым!")
        if len(value) > MAX_NAME_LENGTH:
            raise ValueError(f"Название трека не может быть длиннее {MAX_NAME_LENGTH} символов.")
        self._title = value

    @property
    def artist(self):
        """
        Возвращает имя исполнителя

        :return: Имя исполнителя
        """
        return self._artist
    @artist.setter
    def artist(self, value:str):
        """
        Устанавливает имя исполнителя с валидацией

        :param value: Новое имя исполнителя
        :return: Ничего не возвращает, обновляет данные
        """
        if not value or not isinstance(value, str):
            raise ValueError("Имя исполнителя не может быть пустым!!")
        if len(value) > MAX_NAME_LENGTH:
            raise ValueError(f"Имя исполнителя не может быть длиннее {MAX_NAME_LENGTH} символов.")
        self._artist = value

    @property
    def duration(self):
        """
        Возвращает длительность трека

        :return: Длительность трека в секундах
        """
        return self._duration
    @duration.setter
    def duration(self, value:int):
        """
        Устанавливает длительность трека с валидацией

        :param value: Новая длительность трека в секундах
        :return: Ничего не возвращает, обновляет данные
        """
        if not isinstance(value, int):
            raise TypeError("Длительность трека должна быть целым числом!")
        if not (MIN_DURATION <= value <= MAX_DURATION):
            raise ValueError(f"Длительность трека должна быть от {MIN_DURATION} до {MAX_DURATION} секунд.")
        self._duration = value

    def get_duration_formatted(self):
        """
        Возвращает длительность трека в формате ММ:СС

        :return: Строка с отформатированной длительностью
        """
        minutes = self.duration // SECOND_IN_MINUTE
        seconds = self.duration % SECOND_IN_MINUTE
        return f"{minutes}:{seconds:02d}"

    def __str__(self):
        """
        Возвращает строковое представление трека

        :return: Строка в формате "Исполнитель - Название (ММ:СС)"
        """
        return f"{self.artist} - {self.title} ({self.get_duration_formatted()})"
    def __repr__(self):
        """
        Возвращает официальное строковое представление трека

        :return: Строка для отладки
        """
        return f"Track('{self.title}', '{self.artist}', {self.duration})"
    def __eq__(self, other:object) -> bool:
        """
        Проверяет равенство двух треков по названию и исполнителю

        :param other: Другой объект для сравнения
        :return: True, если треки равны, иначе False
        """
        if not isinstance(other, Track):
            return False
        return self._title == other._title and self._artist == other._artist

if __name__ == '__main__':
    pass
