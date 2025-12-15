from typing import List, Dict
from dataclasses import dataclass


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    Оптимізує чергу 3D-друку згідно з пріоритетами та обмеженнями принтера
    з використанням жадібного алгоритму.
    """

    jobs = [PrintJob(**job) for job in print_jobs]
    printer = PrinterConstraints(**constraints)

    # Сортуємо завдання за пріоритетом (1 — найвищий),
    # зберігаючи відносний порядок однакових пріоритетів
    jobs.sort(key=lambda job: job.priority)

    print_order: List[str] = []
    total_time = 0

    current_group: List[PrintJob] = []
    current_volume = 0.0
    current_max_time = 0

    for job in jobs:
        # Перевіряємо, чи можна додати модель у поточну групу
        can_add = (
            len(current_group) < printer.max_items
            and current_volume + job.volume <= printer.max_volume
        )

        if can_add:
            current_group.append(job)
            current_volume += job.volume
            current_max_time = max(current_max_time, job.print_time)
        else:
            # Завершуємо поточну групу
            for item in current_group:
                print_order.append(item.id)
            total_time += current_max_time

            # Починаємо нову групу
            current_group = [job]
            current_volume = job.volume
            current_max_time = job.print_time

    # Завершуємо останню групу
    if current_group:
        for item in current_group:
            print_order.append(item.id)
        total_time += current_max_time

    return {
        "print_order": print_order,
        "total_time": total_time,
    }


# Тестування
def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150},
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150},
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120},
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2,
    }

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(result1)

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(result2)

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(result3)


if __name__ == "__main__":
    test_printing_optimization()
