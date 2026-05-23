# tests/type_d/test_L2.py
import time
from type_d_performance.L2.trainer import train_epochs_slow, train_epochs_fast


def test_same_loss():
    assert abs(train_epochs_slow(10) - train_epochs_fast(10)) < 1e-6


def test_speed_after_fix():
    t0 = time.perf_counter()
    train_epochs_slow(50)
    elapsed = time.perf_counter() - t0
    assert elapsed < 2.0, (
        f"BUG: took {elapsed:.3f}s. Move pd.read_csv() outside loop in trainer.py line 12"
    )
