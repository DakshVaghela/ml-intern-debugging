# type_c_env/L2/data_reader.py
import pandas as pd


def read_sample_data() -> pd.DataFrame:
    """
    BUG LINE 8: "data/sample.csv" is relative to CWD, not to this file's location.
    Works from type_c_env/L2/ but fails from project root.
    Fix: use Path(__file__).parent / "data" / "sample.csv"
    """
    df = pd.read_csv("data/sample.csv")  # BUG LINE 8: CWD-relative path
    return df
