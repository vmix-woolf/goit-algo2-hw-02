### Algorithms Practice

Алгоритмічні завдання на Python з використанням Poetry та pytest.
Одна задача — один файл.

#### Вимоги
- Python 3.12+
- Poetry 2.x

#### Структура проєкту
```
algorithms/
├── pyproject.toml
├── poetry.lock
├── README.md
├── tasks/
│   ├── __init__.py
│   ├── task_01.py
│   └── task_02.py
└── tests/
    ├── conftest.py
    ├── test_task_01.py
    └── test_task_02.py
```

#### Налаштування
```poetry install```
```poetry env use python3.12```

#### Запуск тестів
```poetry run pytest```

#### Завдання
- Task 1 — пошук мінімального та максимального елементів (divide & conquer)
- Task 2 — оптимізація черги 3D-принтера (greedy algorithm)
