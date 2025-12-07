#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Точка входа для запуска приложения
"""
import sys
import os

# Добавляем текущую директорию в путь, если её там нет
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

# Импортируем и запускаем main
try:
    from parser.__main__ import main
    main()
except ImportError as e:
    print(f"[ERROR] Ошибка импорта: {e}")
    print(f"[DEBUG] Текущая директория: {current_dir}")
    print(f"[DEBUG] sys.path: {sys.path}")
    print(f"[DEBUG] Содержимое директории: {os.listdir(current_dir)}")
    if os.path.exists(os.path.join(current_dir, 'parser')):
        print(f"[DEBUG] Содержимое parser: {os.listdir(os.path.join(current_dir, 'parser'))}")
    raise

