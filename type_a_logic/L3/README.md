# Type A — L3: Logic Bug (40 minutes)

**Time limit: 40 minutes. Start a timer NOW.**
**No AI tools. No hints.**

---

## Scenario

A colleague reports 95% accuracy on a dataset that is 90% class 0, 10% class 1. You suspect the metric is misleading.

## Task

1. Run `python type_a_logic/L3/run.py`
2. Examine the test class distribution
3. Read `type_a_logic/L3/splitter.py` — why is the test set class balance wrong?
4. Fix the bug
5. Re-run and observe accuracy change

## Verify

```bash
pytest tests/type_a/test_L3.py -v
```
