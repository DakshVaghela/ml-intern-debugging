# Type A — L2: Logic Bug (25 minutes)

**Time limit: 25 minutes. Start a timer now.**
**No AI tools.**

---

## Symptom

Mean normalization runs without error but produces wrong output. Column means are not ~0 after normalization.

## Task

Open `type_a_logic/L2/normalizer.py`. Read `mean_normalize()` carefully. Look at how `axis` is used on line 11.

## Partial Hint

`np.mean(X, axis=0)` → mean of each **column**.
`np.mean(X, axis=1)` → mean of each **row**.

Which should feature normalization use?

## Verify

```bash
pytest tests/type_a/test_L2.py -v
python type_a_logic/L2/run.py
```
