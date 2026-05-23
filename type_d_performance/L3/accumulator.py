# type_d_performance/L3/accumulator.py
import numpy as np
import pandas as pd


def process_batches_slow(n_batches: int = 200, batch_size: int = 1000) -> pd.DataFrame:
    """
    BUG LINE 12: accumulates DataFrame copies — memory grows O(n_batches).
    Fix: accumulate list of dicts, build single DataFrame at end.
    """
    all_results = []
    for i in range(n_batches):
        batch = pd.DataFrame({
            "feature_a": np.random.randn(batch_size),
            "feature_b": np.random.randn(batch_size),
            "batch_id": i,
        })
        all_results.append(batch)  # BUG LINE 12: each DataFrame copy stays in memory
    return pd.concat(all_results, ignore_index=True)


def process_batches_fast(n_batches: int = 200, batch_size: int = 1000) -> pd.DataFrame:
    """Reference: accumulate dicts, build DataFrame once."""
    records = []
    for i in range(n_batches):
        batch_a = np.random.randn(batch_size)
        batch_b = np.random.randn(batch_size)
        for a, b in zip(batch_a, batch_b):
            records.append({"feature_a": a, "feature_b": b, "batch_id": i})
    return pd.DataFrame(records)
