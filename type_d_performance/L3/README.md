# Type D — L3: Performance (45 minutes)

**Time limit: 45 minutes. Start a timer NOW.**
**No AI tools. No hints.**

---

## Scenario

Batch processing crashes with `MemoryError` on large inputs. Memory grows linearly with batch count.

## Task

1. Run `python type_d_performance/L3/run.py` — observe peak memory difference
2. Read `type_d_performance/L3/accumulator.py`
3. In `process_batches_slow()`, find why memory grows with every batch
4. Fix it — result DataFrame must be correct (same shape)

## Verify

```bash
pytest tests/type_d/test_L3.py -v
```
