#!/usr/bin/env python3

from setuptools import setup, find_packages

setup(
    name='music_collection',
    version='0.0.3',
    packages=find_packages("."),
    scripts=['bin/music.py'],
    url='https://github.com/Shalygina-Anastasia/music_collection/',
    license='Apache-2',
    author='Анастасия Шалыгина',
    author_email='shalygina.as@edu.spbstu.ru',
    description='Курсовая работа "Музыкальная коллекция"',
    include_package_data=True,
    install_requires=[],
)
