# mathtool

Консольное приложение для расчётов над уравнениями и числовыми последовательностями,
а также для работы с массивами целых чисел.

## Команды

| Команда | Назначение |
|---|---|
| `solve` | решить уравнение A·x² + B·x + C = 0 |
| `stats` | показатели числовой последовательности |
| `series` | сумма знакочередующегося ряда |
| `integrate` | интеграл методом левых прямоугольников |
| `fill` | создать массив случайных целых чисел |
| `sort` | отсортировать массив (`bubble`, `selection`, `insertion`, `counting`, `quick`, `merge`, `heap`) |
| `search` | двоичный поиск в массиве по возрастанию |
| `select` | порядковая статистика (значение на месте k после сортировки) |
| `shuffle` | перемешать массив |

Справка: `python mathtool.py --help` и `python mathtool.py <команда> --help`.

Примеры:

```
python mathtool.py fill -c 20 --min -10 --max 10 --seed 1 -o small.txt
python mathtool.py sort -m counting -i small.txt -o sorted.txt
python mathtool.py search -v 5 -i sorted.txt
python mathtool.py select -k 4 -i selection.txt --seed 1
python mathtool.py shuffle -i selection.txt --seed 1 -o shuffled.txt
```

## Структура проекта

```
mathtool.py          обработчики команд, чтение и запись файлов
cli.py               параметры команд
calc/arrays.py       константы, генерация, shuffle, проверка данных, двоичный поиск
calc/sorting.py      семь сортировок и таблица METHODS
calc/selection.py    partition и statistic (порядковая статистика)
tests/               модульные тесты (unittest)
tests.txt            команды и ожидаемый вывод для ручной проверки
```

## Запуск тестов

Все модульные тесты запускаются одной командой из корня проекта:

```
python -m unittest discover -s tests -v
```

- `discover` находит файлы `test*.py`; `-s tests` задаёт каталог поиска; `-v` показывает имя и результат каждого теста.
- Успешный запуск заканчивается строками `Ran 31 tests in ...s` и `OK`.
- `FAILED` означает неверный результат (`AssertionError`), `ERROR` — тест не смог выполниться (например, ошибка импорта).
- Строка `Ran 0 tests` означает, что тесты не найдены: проверьте, что команда запущена из корня проекта и что имена файлов, классов и методов начинаются с `test`.

Запуск отдельного файла или теста:

```
python -m unittest discover -s tests -p "test_selection.py" -v
python -m unittest tests.test_selection.StatisticTests.test_duplicates -v
```

### Что проверяют тесты

| Файл | Что проверяется |
|---|---|
| `tests/test_selection.py` | `statistic`: все k, повторы, одинаковые значения, ошибки (`ValueError`), состав списка после поиска |
| `tests/test_arrays.py` | `shuffle`: состав, пустой список, один элемент, повторы, воспроизводимость с одним seed |
| `tests/test_sorting.py` | все методы из `METHODS` в обоих направлениях, возврат `None` |
| `tests/test_search.py` | двоичный поиск: найденное и отсутствующее значение, повторы, индекс 0 |
| `tests/test_entrypoint.py` | импорт `mathtool` не запускает команды; есть `if __name__ == "__main__"` |

Тесты вызывают расчётные функции напрямую: CLI, файлы и ввод с клавиатуры в них не используются.

## Проверка команд вручную

`tests.txt` содержит команды, ожидаемый вывод и коды возврата для всех команд; выполнять по порядку.
Замеры времени сортировок: `python benchmark.py` (таблица дописывается в конец `tests.txt`).

