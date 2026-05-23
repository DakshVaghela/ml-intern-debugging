# Type B — L1: Crash (15 minutes)

**Time limit: 15 minutes. Start a timer now.**
**No AI tools.**

---

## Task

```bash
python type_b_crashes/L1/run.py
```

It crashes. Read the traceback. Answer:
1. What is the error type?
2. What key is being accessed?
3. What keys actually exist in the dict?

## Hint

Print the dict keys before the crash: `print(config.keys())`

## Fix

Find the wrong key in `type_b_crashes/L1/config_reader.py` line 9.

## Verify

```bash
pytest tests/type_b/test_L1.py -v
```
