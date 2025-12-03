#!/usr/bin/env python3
"""
Запуск приложения "Будь первым!" - Фитнес тренажер
"""
import sys
import os

# Добавляем директорию в путь для импорта
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import main

if __name__ == "__main__":
    main()