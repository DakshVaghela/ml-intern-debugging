# Type D — L2: Performance (30 minutes)

**Time limit: 30 minutes. Start a timer now.**
**No AI tools.**

---

## Symptom

Training loop with 50 epochs is much slower than expected.

## Task

Open `type_d_performance/L2/trainer.py`. Find where the CSV file is read.

## Partial Hint

Is `pd.read_csv()` inside or outside the training loop?

## Fix

Move `pd.read_csv()` to before the loop. Data does not change between epochs.

## Verify

```bash
pytest tests/type_d/test_L2.py -v
python type_d_performance/L2/run.py
```
