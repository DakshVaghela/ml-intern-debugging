# tests/type_a/test_L1.py
from type_a_logic.L1.metrics import calculate_accuracy, calculate_error_rate


def test_accuracy_perfect():
    assert calculate_accuracy([0, 1, 2], [0, 1, 2]) == 1.0


def test_accuracy_half():
    assert calculate_accuracy([0, 0, 1, 1], [0, 1, 0, 1]) == 0.5


def test_accuracy_zero():
    assert calculate_accuracy([0, 0], [1, 1]) == 0.0


def test_accuracy_not_inflated():
    result = calculate_accuracy([0, 1, 1, 0, 1], [0, 1, 0, 0, 1])
    assert result != 1.0, "BUG: accuracy should not be 1.0 when predictions are wrong"
    assert abs(result - 0.8) < 1e-9, f"Expected 0.8, got {result}"


def test_accuracy_plus_error_equals_one():
    y_true = [0, 1, 1, 0, 1, 0]
    y_pred = [0, 0, 1, 0, 1, 1]
    assert abs(calculate_accuracy(y_true, y_pred) + calculate_error_rate(y_true, y_pred) - 1.0) < 1e-9
