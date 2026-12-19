# Project 2: Fix Tests

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/project-2-fix-tests/actions/workflows/ci.yml/badge.svg)

A Python/pytest demo showing an automated fix loop: run tests, diagnose failures, patch code, rerun tests, and stop when all tests pass.

## What This Solves

Small bugs are easy to miss when feedback is manual. This project demonstrates a conditional loop with a maker-checker pattern (via Claude Code `/goal`) where test output drives the next fix until the suite passes.

## Architecture

```mermaid
flowchart LR
    A[Run pytest] --> B{Tests pass?}
    B -- No --> C[Inspect failing tests / code]
    C --> D[Fix calculator.py]
    D --> A
    B -- Yes --> E[Stop: verified passing state]
```

## Files

| File | Purpose |
|---|---|
| `calculator.py` | Simple arithmetic functions (`add`, `subtract`) |
| `test_calculator.py` | Pytest cases for `add` and `subtract` |
| `README.md` | Case-study documentation and preserved evidence |

## The Bug (Preserved Evidence)

In `calculator.py`, the `subtract` function contained a bug where addition (`+`) was used instead of subtraction (`-`):

```python
def subtract(a, b):
    # Bug: using + instead of -
    return a + b
```

This caused `test_subtract_basic` and `test_subtract_negative` in `test_calculator.py` to fail during initial execution.

Fix applied:

```python
def subtract(a, b):
    return a - b
```

## Results (Preserved Evidence)

- **Total Attempts Taken:** 2
- **Initial Run (Attempt 1):** 2 failed, 1 passed
- **Final Run (Attempt 2):** 3 passed

### Final `pytest` Output

```text
============================= test session starts =============================
platform win32 -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\dev-sohail\project-2-fix-tests
plugins: anyio-4.14.2
collected 3 items

test_calculator.py ...                                                   [100%]

============================== 3 passed in 0.07s ==============================
```

## How to Run

Run the following commands in your terminal in order:

1. Start Claude Code:
   ```bash
   claude
   ```

2. Set the goal prompt in Claude Code:
   ```text
   /goal Fix the code in calculator.py until all tests in test_calculator.py pass when running pytest. Show me the test output each time. Stop after 6 attempts if it still fails.
   ```

3. Verify independently in terminal:
   ```bash
   pytest -v
   ```

## Quality / CI

GitHub Actions quality CI (`.github/workflows/ci.yml`) runs on push/PR to `main`/`master` and checks:
- required files exist and are non-empty
- UTF-8 decode, no BOM, no NUL bytes, no `U+FFFD`, LF line endings
- lightweight Markdown/YAML sanity
- `python -m pytest -q`

## Limitations

- Small demo artifact (single bug/fix loop), not a production CI repair system.
- The final pytest output is preserved as historical evidence from the original run.

## License

MIT - see [LICENSE](./LICENSE).