# tests/type_b/test_L2.py
import pytest
from type_b_crashes.L2.feature_processor import process_input


def test_no_type_error():
    payload = {"features": "5.1,3.5,1.4,0.2", "label": "setosa"}
    try:
        result = process_input(payload)
    except TypeError as e:
        pytest.fail(
            f"BUG: TypeError: {e}. "
            "Fix line 12: [float(x) for x in raw_input['features'].split(',')]"
        )


def test_correct_mean():
    payload = {"features": "2.0,4.0,6.0,8.0", "label": "test"}
    result = process_input(payload)
    assert abs(result["mean_feature"] - 5.0) < 1e-6
