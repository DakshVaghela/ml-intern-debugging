# tests/type_b/test_L1.py
import pytest
from type_b_crashes.L1.config_reader import load_model_config


def test_no_key_error():
    config = {"model_type": "RandomForest", "n_estimators": 100}
    try:
        load_model_config(config)
    except KeyError as e:
        pytest.fail(f"BUG: KeyError {e}. Change 'model_name' to 'model_type' in config_reader.py line 9")


def test_returns_correct_string():
    config = {"model_type": "SVC", "n_estimators": 10}
    result = load_model_config(config)
    assert "SVC" in result


def test_missing_key_still_raises():
    with pytest.raises(KeyError):
        load_model_config({"wrong_key": "value"})
