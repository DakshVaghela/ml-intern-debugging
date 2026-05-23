# Type A — L1: Logic Bug (15 minutes)

**Time limit: 15 minutes. Start a timer now.**
**No AI tools.**

---

## Task

```bash
python type_a_logic/L1/run.py
```

Output shows accuracy is NOT 1.0 even though predictions are perfect. Find the bug.

## Hint

Open `type_a_logic/L1/metrics.py` line 8. The formula for accuracy is: `correct_predictions / total_predictions`. Does line 8 implement that exactly?

## Verify

```bash
pytest tests/type_a/test_L1.py -v
```
