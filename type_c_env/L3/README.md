# Type C — L3: Env Bug (40 minutes)

**Time limit: 40 minutes. Start a timer NOW.**
**No AI tools. No hints.**

---

## Scenario

A server starts without errors. `/health` works. But `/predict` crashes with `ImportError`. The error doesn't appear at startup.

## Reproduce

```bash
python type_c_env/L3/run.py
```

## Task

1. What module is missing?
2. Find where it's imported in `inference.py` — is it at top-level or inside a function?
3. Explain why the error only appears when the function is called, not at import time
4. Fix `type_c_env/L3/requirements.txt`
5. Install and re-run

## Verify

```bash
pytest tests/type_c/test_L3.py -v
```
