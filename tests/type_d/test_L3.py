# tests/type_d/test_L3.py
import tracemalloc
from type_d_performance.L3.accumulator import process_batches_slow, process_batches_fast


def test_same_shape():
    assert process_batches_slow(10, 50).shape == process_batches_fast(10, 50).shape


def test_memory_does_not_scale_with_batches():
    """After fix, peak memory should not grow linearly with n_batches."""
    tracemalloc.start()
    process_batches_slow(n_batches=10, batch_size=200)
    _, peak_10 = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    tracemalloc.start()
    process_batches_slow(n_batches=100, batch_size=200)
    _, peak_100 = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    ratio = peak_100 / peak_10
    assert ratio < 4.0, (
        f"BUG: peak memory scaled {ratio:.1f}x when n_batches increased 10x. "
        "Expected <4x after fix. "
        "Fix: don't accumulate DataFrames — use list of dicts or del batch in accumulator.py line 12."
    )
