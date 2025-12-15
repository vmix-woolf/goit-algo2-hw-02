from typing import Sequence, Tuple


def find_min_max(arr: Sequence[int]) -> Tuple[int, int]:
    """
    Повертає мінімальний та максимальний елементи масиву
    з використанням підходу «розділяй і володарюй».
    """

    # Базовий випадок: один елемент
    if len(arr) == 1:
        return arr[0], arr[0]

    # Базовий випадок: два елементи
    if len(arr) == 2:
        return (arr[0], arr[1]) if arr[0] <= arr[1] else (arr[1], arr[0])

    # Рекурсивний випадок
    mid = len(arr) // 2

    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    # Об'єднання результатів
    return min(left_min, right_min), max(left_max, right_max)


def solve():
    data = [3, 1, 9, -2, 7, 4]
    result = find_min_max(data)
    print(result)


if __name__ == "__main__":
    solve()
