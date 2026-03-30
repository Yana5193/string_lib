# StringLib — библиотека для работы со строками

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Test](https://img.shields.io/badge/tests-passing-brightgreen.svg)](test/)

**StringLib** — это простая и легковесная Python-библиотека для базовых операций со строками. Разработана для использования в учебных целях и небольших проектах.

# Содержание

- Возможности
- Установка
- Разработка
- Тестирование
- Лицензия

##  Возможности

-  **Переворот строки** — быстро перевернуть любую строку
-  **Подсчет слов** — определить количество слов в тексте
-  **Изменение регистра** — преобразование в верхний/нижний регистр
-  **Очистка пробелов** — удаление лишних пробелов
-  **Проверка палиндромов** — определить, является ли строка палиндромом

##  Установка

### Системные требования
- Python 3.7 или выше
- pip (менеджер пакетов Python)

### Установка зависимостей
make install

### Или вручную
pip install -r requirements.txt
## Разработка
### Cтруктура:
string_lib/
├── string_lib/                 
│   ├── __init__.py             
│   └── string_lib.py                
├── test/                    
│   ├── __init__.py
│   └── test_string_lib.py            
├── Makefile                    
├── setup.py                   
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore

## Тестирование

### Запуск тестов

```bash
### Запуск всех тестов через Makefile
make test

### Запуск конкретного теста
python -m pytest test/test_string_lib.py -k test_reverse

### Запуск с подробным выводом
python -m pytest test/test_string_lib.py -v



## Лицензия
Проект распространяется под лицензией MIT. Подробнее см. файл LICENSE.