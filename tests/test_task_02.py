from tasks.task_02 import optimize_printing


def test_same_priority_jobs():
    """
    Тест 1: Завдання однакового пріоритету
    """
    jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150},
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2,
    }

    result = optimize_printing(jobs, constraints)

    assert result["print_order"] == ["M1", "M2", "M3"]
    assert result["total_time"] == 270


def test_different_priorities():
    """
    Тест 2: Завдання різних пріоритетів
    """
    jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150},
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2,
    }

    result = optimize_printing(jobs, constraints)

    assert result["print_order"] == ["M2", "M1", "M3"]
    assert result["total_time"] == 270


def test_volume_constraint_exceeded():
    """
    Тест 3: Перевищення обмеження об'єму
    """
    jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120},
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2,
    }

    result = optimize_printing(jobs, constraints)

    assert result["print_order"] == ["M1", "M2", "M3"]
    assert result["total_time"] == 450


def test_single_job():
    """
    Edge-case: одне завдання
    """
    jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 60},
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2,
    }

    result = optimize_printing(jobs, constraints)

    assert result["print_order"] == ["M1"]
    assert result["total_time"] == 60


def test_each_job_in_separate_group_due_to_items_limit():
    """
    Edge-case: max_items = 1 → кожна модель друкується окремо
    """
    jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 100},
        {"id": "M2", "volume": 100, "priority": 1, "print_time": 200},
    ]

    constraints = {
        "max_volume": 500,
        "max_items": 1,
    }

    result = optimize_printing(jobs, constraints)

    assert result["print_order"] == ["M1", "M2"]
    assert result["total_time"] == 300
