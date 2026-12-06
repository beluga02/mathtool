"""Порядковая статистика: разбиение Ломуто и поиск (quickselect)."""
import random


def partition(values, left, right, rng):
    """Разбиение Ломуто части left..right; возвращает позицию опорного."""
    q = rng.randint(left, right)                  # случайный опорный (границы включены)
    values[q], values[right] = values[right], values[q]
    pivot = values[right]
    i = left
    for j in range(left, right):
        if values[j] <= pivot:                    # собираем слева значения <= опорного
            values[i], values[j] = values[j], values[i]
            i += 1
    values[i], values[right] = values[right], values[i]   # опорный на своё место
    return i


def statistic(values, k, seed=None):
    """Возвращает значение, которое стояло бы на месте k после сортировки.

    k считается с 1. Список переставляется, но не сортируется целиком.
    Пустой список и недопустимый k вызывают ValueError.
    """
    if not values:
        raise ValueError("массив пуст")
    if isinstance(k, bool) or not isinstance(k, int):
        raise ValueError("номер статистики должен быть целым числом")
    if not 1 <= k <= len(values):
        raise ValueError(f"номер статистики вне диапазона 1..{len(values)}")
    rng = random.Random(seed)                     # один генератор на вызов
    target = k - 1                                # индекс в исходном списке
    left, right = 0, len(values) - 1
    while left < right:
        p = partition(values, left, right, rng)
        if target == p:
            return values[p]
        if target < p:                            # ответ слева от опорного
            right = p - 1
        else:                                     # ответ справа от опорного
            left = p + 1
    return values[left]