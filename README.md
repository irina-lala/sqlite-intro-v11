# sqlite-intro-v11

Лабораторная работа № 5 по дисциплине «Информатика».
Вариант 11 — Принтеры.

## Поля таблицы printers
- id — INTEGER PRIMARY KEY
- name — TEXT, модель принтера
- category — TEXT, тип печати
- value — INTEGER, скорость печати, стр/мин

## Запуск
python main.py
# или
python3 main.py

## Выполненные операции
1. CREATE TABLE printers
2. INSERT — 8 записей
3. SELECT * — все записи
4. WHERE category = 'Лазерный'
5. WHERE value > 20
6. ORDER BY value DESC
7. UPDATE value по id = 2 (18 -> 25)
8. DELETE по id = 6

Проверено: программа запускается без ошибок.
Автор: ИВБ-615.
