# tests/type_d/test_L2.py
import time
from type_d_performance.L2.trainer import train_epochs_slow, train_epochs_fast


def test_same_loss():
    assert abs(train_epochs_slow(10) - train_epochs_fast(10)) < 1e-6


def test_speed_after_fix():
    from type_d_performance.L2.trainer import benchmark
    result = benchmark(n_epochs=50)
    slow, fast = result["slow_seconds"], result["fast_seconds"]
    assert slow < fast * 3, (
        f"BUG: slow ({slow:.4f}s) is {slow/fast:.1f}x slower than fast ({fast:.4f}s). "
        "Expected <3x after fix. Move pd.read_csv() outside loop in trainer.py line 12."
    )
