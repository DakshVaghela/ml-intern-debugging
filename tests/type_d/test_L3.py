# tests/type_d/test_L3.py
import tracemalloc
from type_d_performance.L3.accumulator import process_batches_slow, process_batches_fast


def test_same_shape():
    assert process_batches_slow(10, 50).shape == process_batches_fast(10, 50).shape


def test_memory_after_fix():
    tracemalloc.start()
    process_batches_slow(50, 200)
    _, peak_slow = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    tracemalloc.start()
    process_batches_fast(50, 200)
    _, peak_fast = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    ratio = peak_slow / peak_fast
    assert ratio < 5.0, (
        f"Memory ratio {ratio:.1f}x too high. Fix: use list of dicts in accumulator.py line 12"
    )
