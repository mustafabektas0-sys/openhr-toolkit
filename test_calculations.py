import pytest

from src.calculations import calculate_overtime_hours


def test_no_overtime_when_worked_less_than_standard():
    assert calculate_overtime_hours(6, 7.5) == 0


def test_no_overtime_when_worked_equals_standard():
    assert calculate_overtime_hours(7.5, 7.5) == 0


def test_overtime_when_worked_exceeds_standard():
    assert calculate_overtime_hours(9, 7.5) == 1.5


def test_negative_worked_hours_are_rejected():
    with pytest.raises(ValueError):
        calculate_overtime_hours(-1, 7.5)
