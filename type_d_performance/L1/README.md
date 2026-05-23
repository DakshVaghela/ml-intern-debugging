# Type D — L1: Performance (20 minutes)

**Time limit: 20 minutes. Start a timer now.**
**No AI tools.**

---

## Symptom

Label encoding is slow — seconds for 5000 labels.

## Task

Open `type_d_performance/L1/label_encoder.py`. Find the O(n²) operation in `encode_labels_slow()` at line 9.

## Hint

What data structure allows O(1) lookup by key? How could you replace the list search?

## Fix

Build a dict `{label: id}` before the loop. Replace `unique_labels.index(label)` with a dict lookup.

## Verify

```bash
pytest tests/type_d/test_L1.py -v
python type_d_performance/L1/run.py
```
