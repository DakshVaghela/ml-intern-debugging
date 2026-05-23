# tests/type_a/test_L2.py
import numpy as np
from type_a_logic.L2.normalizer import mean_normalize, mean_normalize_correct


def test_column_means_near_zero():
    X = np.array([[1.0, 100.0], [2.0, 200.0], [3.0, 300.0], [4.0, 400.0]])
    result = mean_normalize(X)
    np.testing.assert_allclose(result.mean(axis=0), [0.0, 0.0], atol=1e-6,
        err_msg="BUG: column means not ~0. Change axis=1 to axis=0 in normalizer.py line 11")


def test_output_shape():
    X = np.random.randn(10, 4)
    assert mean_normalize(X).shape == X.shape


def test_matches_correct_impl():
    X = np.random.RandomState(42).randn(20, 5)
    np.testing.assert_allclose(mean_normalize(X), mean_normalize_correct(X), atol=1e-6)
