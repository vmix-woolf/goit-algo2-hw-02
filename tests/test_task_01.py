from tasks.task_01 import find_min_max


def test_single_element():
    assert find_min_max([5]) == (5, 5)


def test_two_elements():
    assert find_min_max([3, 1]) == (1, 3)


def test_multiple_elements():
    assert find_min_max([3, 1, 9, -2, 7, 4]) == (-2, 9)


def test_all_equal():
    assert find_min_max([2, 2, 2, 2]) == (2, 2)


def test_negative_numbers():
    assert find_min_max([-5, -1, -10, -3]) == (-10, -1)
