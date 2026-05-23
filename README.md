# ml-intern-debugging

12 debugging exercises: 4 bug types × 3 difficulty levels.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Exercise Map

| Type | L1 (15-20 min) | L2 (25-30 min) | L3 (40-45 min) |
|------|---------------|---------------|---------------|
| A — Logic | Wrong accuracy formula | Wrong numpy axis | Missing stratify |
| B — Crashes | KeyError wrong key | TypeError string→float | AttributeError 3-file chain |
| C — Env | Missing env var | Wrong relative path | Missing dependency |
| D — Performance | O(n²) list lookup | CSV loaded in loop | DataFrame memory leak |

## Run All Tests

```bash
pytest tests/ -v
```

## No-AI Policy

Each exercise has a time limit. If you run out of time, stop and write where you got stuck — that is more valuable than getting the answer from AI.

## Submitting

Create a PR for each exercise you complete. Include in the PR description:
- Test output (`pytest tests/type_X/test_LY.py -v`)
- What the bug was and where you found it
- How long it took
