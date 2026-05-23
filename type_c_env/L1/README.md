# Type C — L1: Env Bug (15 minutes)

**Time limit: 15 minutes. Start a timer now.**
**No AI tools.**

---

## Task

```bash
python type_c_env/L1/run.py
```

It crashes. Read the error.

## Hint

Check `type_c_env/L1/.env.example`. The code expects an environment variable.

Fix options:
1. `export MODEL_PATH=/tmp/model.pkl` in your shell
2. Create `.env` from `.env.example` and add `from dotenv import load_dotenv; load_dotenv()` to `model_loader.py`

## Verify

```bash
pytest tests/type_c/test_L1.py -v
```
