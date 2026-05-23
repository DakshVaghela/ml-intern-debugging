# tests/type_b/test_L3.py
import pytest
from type_b_crashes.L3.pipeline_a import load_samples
from type_b_crashes.L3.pipeline_b import run_stage_b
from type_b_crashes.L3.pipeline_c import run_pipeline


def test_load_samples_returns_list():
    result = load_samples(3)
    assert isinstance(result, list), (
        f"BUG: load_samples returned {type(result).__name__}. "
        "Fix pipeline_a.py line 6: return samples directly."
    )


def test_run_stage_b_no_crash():
    try:
        run_stage_b()
    except (AttributeError, TypeError) as e:
        pytest.fail(f"BUG: {type(e).__name__}: {e}. Root cause in pipeline_a.py.")


def test_run_pipeline_correct():
    result = run_pipeline()
    assert "mean_feature" in result
    assert "mean_feature_squared" in result
