# tests/type_a/test_L3.py
import pytest
from type_a_logic.L3.splitter import create_imbalanced_dataset, split_and_train


def test_fixed_split_preserves_minority():
    X, y = create_imbalanced_dataset(500, random_state=42)
    result = split_and_train(X, y)
    assert result["n_test_minority"] > 0, (
        "BUG: no minority class in test set. Add stratify=y to train_test_split in splitter.py"
    )
    minority_ratio = result["test_class_distribution"].get(1, 0.0)
    assert 0.05 <= minority_ratio <= 0.20, (
        f"Minority ratio {minority_ratio:.2f} outside [0.05, 0.20]. Add stratify=y."
    )


def test_accuracy_realistic():
    X, y = create_imbalanced_dataset(500)
    result = split_and_train(X, y)
    assert 0.5 < result["accuracy"] < 1.0
