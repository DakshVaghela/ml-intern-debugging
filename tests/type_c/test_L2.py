# tests/type_c/test_L2.py
import pytest
import pandas as pd


def test_read_from_project_root():
    from type_c_env.L2.data_reader import read_sample_data
    try:
        df = read_sample_data()
    except FileNotFoundError as e:
        pytest.fail(
            f"BUG: FileNotFoundError: {e}. "
            "Fix: use Path(__file__).parent / 'data' / 'sample.csv' in data_reader.py line 8"
        )
    assert isinstance(df, pd.DataFrame)
    assert len(df) > 0
    assert "label" in df.columns
