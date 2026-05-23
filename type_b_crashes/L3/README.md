# Type B — L3: Crash (40 minutes)

**Time limit: 40 minutes. Start a timer NOW.**
**No AI tools. No hints.**

---

## Task

```bash
python type_b_crashes/L3/run.py
```

Crash is `AttributeError` in `pipeline_b.py`. Root cause is in `pipeline_a.py`.

Trace the call chain:
1. `run.py` → `pipeline_c.run_pipeline()`
2. → `pipeline_b.run_stage_b()`
3. → `pipeline_a.load_samples()`

Find the wrong return type in `pipeline_a.py`. Fix ONLY `pipeline_a.py`.

## Verify

```bash
pytest tests/type_b/test_L3.py -v
```
