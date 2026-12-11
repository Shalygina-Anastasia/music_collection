#!/usr/bin/env python3

"""
Модуль __init__.py: инициализация пакета music_collection.
Импортирует все классы для удобного доступа
"""

from .track import Track
from .artist import Artist
from .playlist import Playlist

__all__ = [
    "Track",
    "Artist",
    "Playlist",
]
