# tests/type_d/test_L1.py
import time
import pytest
from type_d_performance.L1.label_encoder import encode_labels_slow, encode_labels_fast


def test_correct_output():
    labels = ["cat", "dog", "cat", "bird"]
    assert encode_labels_slow(labels) == encode_labels_fast(labels)


def test_performance_after_fix():
    import random, string
    # Large vocab required — small vocab makes list.index() O(small_constant) not O(n)
    rng = random.Random(42)
    vocab = [''.join(rng.choices(string.ascii_lowercase, k=5)) for _ in range(5000)]
    labels = [rng.choice(vocab) for _ in range(10000)]
    t0 = time.perf_counter()
    encode_labels_slow(labels)
    elapsed = time.perf_counter() - t0
    assert elapsed < 0.05, (
        f"BUG: took {elapsed:.3f}s for 10000 labels with 5000-item vocab. "
        "Fix: replace list.index() with dict lookup in label_encoder.py line 9"
    )
