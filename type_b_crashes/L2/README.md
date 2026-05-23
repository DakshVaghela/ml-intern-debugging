# Type B — L2: Crash (25 minutes)

**Time limit: 25 minutes. Start a timer now.**
**No AI tools.**

---

## Task

```bash
python type_b_crashes/L2/run.py
```

Read the full traceback from **bottom to top**. The last line tells you the error type.

## Partial Hint

What type was passed to `compute_mean()`? What type does it expect?

## Fix

In `type_b_crashes/L2/feature_processor.py` line 12, convert the string to `list[float]` before passing to `compute_mean()`.

## Verify

```bash
pytest tests/type_b/test_L2.py -v
```
