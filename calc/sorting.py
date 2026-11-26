"""Расчётная часть: сортировки списка целых чисел.

Каждая сортировка изменяет переданный список и возвращает None.
Параметр descending=True задаёт порядок по убыванию.
"""

from calc.arrays import MAX_VALUE, MIN_VALUE


def out_of_order(a, b, descending):
    """Верно, если пара a, b (a стоит левее) расположена не по порядку."""
    if descending:
        return a < b
    return a > b


def bubble(values, descending=False):
    """Сортировка пузырьком с досрочным выходом."""
    n = len(values)
    for i in range(n - 1):
        swapped = False
        # После каждого прохода наибольший (наименьший) элемент встаёт на место
        for j in range(n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break


def selection(values, descending=False):
    """Сортировка выбором."""
    n = len(values)
    for i in range(n - 1):
        # Ищем элемент, который должен стоять на позиции i
        best = i
        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]


def insertion(values, descending=False):
    """Сортировка вставками."""
    for i in range(1, len(values)):
        current = values[i]
        j = i
        # Сдвигаем элементы, стоящие не по порядку, вправо
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


def counting(values, descending=False):
    """Сортировка подсчётом для значений из [MIN_VALUE; MAX_VALUE]."""
    counters = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counters[value - MIN_VALUE] += 1

    # Порядок обхода счётчиков определяет направление сортировки
    if descending:
        indexes = range(len(counters) - 1, -1, -1)
    else:
        indexes = range(len(counters))

    k = 0
    for index in indexes:
        for _ in range(counters[index]):
            values[k] = index + MIN_VALUE
            k += 1


def earlier(a, b, descending):
    """True, если a должно стоять раньше b (строгое сравнение)."""
    return a > b if descending else a < b


def _quick_sort(values, left, right, descending):
    """Сортирует values[left..right]; рекурсия только в меньшую часть."""
    while left < right:
        pivot = values[(left + right) // 2]      # опорное значение, не индекс
        i, j = left, right
        while i <= j:
            while earlier(values[i], pivot, descending):
                i += 1
            while earlier(pivot, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1
        # меньшую часть — рекурсивно, большую — в цикле: глубина O(log n)
        if j - left < right - i:
            _quick_sort(values, left, j, descending)
            left = i
        else:
            _quick_sort(values, i, right, descending)
            right = j
 
 
def quick(values, descending=False):
    """Быстрая сортировка (опорный — средний элемент)."""
    _quick_sort(values, 0, len(values) - 1, descending)


def _merge(values, left, middle, right, descending):
    """Сливает отсортированные части left..middle и middle+1..right."""
    result = []
    i, j = left, middle + 1
    while i <= middle and j <= right:
        if earlier(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:                                    # при равных — левый первым
            result.append(values[i])
            i += 1
    result.extend(values[i:middle + 1])          # остаток левой части
    result.extend(values[j:right + 1])           # остаток правой части
    values[left:right + 1] = result
 
 
def _merge_sort(values, left, right, descending):
    """Рекурсивно сортирует values[left..right] слиянием."""
    if left >= right:
        return
    middle = (left + right) // 2
    _merge_sort(values, left, middle, descending)
    _merge_sort(values, middle + 1, right, descending)
    _merge(values, left, middle, right, descending)
 
 
def merge(values, descending=False):
    """Сортировка слиянием."""
    _merge_sort(values, 0, len(values) - 1, descending)
 
 
def _sift(values, i, size, descending):
    """Просеивает элемент i вниз по куче размера size."""
    while True:
        chosen = i
        for c in (2 * i + 1, 2 * i + 2):
            if c < size and earlier(values[chosen], values[c], descending):
                chosen = c
        if chosen == i:
            return
        values[i], values[chosen] = values[chosen], values[i]
        i = chosen
 
 
def heap(values, descending=False):
    """Пирамидальная сортировка."""
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):          # построение кучи
        _sift(values, i, n, descending)
    for end in range(n - 1, 0, -1):              # вынос корня в конец
        values[0], values[end] = values[end], values[0]
        _sift(values, 0, end, descending)

# Таблица методов: имя из командной строки -> функция сортировки
METHODS = {}
METHODS["bubble"] = bubble
METHODS["selection"] = selection
METHODS["insertion"] = insertion
METHODS["counting"] = counting
METHODS["quick"] = quick
METHODS["merge"] = merge
METHODS["heap"] = heap
