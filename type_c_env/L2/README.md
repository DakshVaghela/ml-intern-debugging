# Type C — L2: Env Bug (25 minutes)

**Time limit: 25 minutes. Start a timer now.**
**No AI tools.**

---

## Task

Try from project root:
```bash
python type_c_env/L2/run.py
```

Then from inside the directory:
```bash
cd type_c_env/L2 && python run.py
```

One works, one doesn't. Why?

## Partial Hint

What is `os.getcwd()` in each case? How does Python resolve relative paths?

## Fix

Open `type_c_env/L2/data_reader.py` line 8. Use `Path(__file__).parent` to anchor the path to the file's own location.

## Verify

```bash
pytest tests/type_c/test_L2.py -v
```
