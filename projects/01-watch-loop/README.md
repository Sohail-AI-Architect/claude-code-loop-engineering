# Project 1: Watch Loop

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/project-1-watch-loop/actions/workflows/ci.yml/badge.svg)
![Pattern](https://img.shields.io/badge/Pattern-Watch%20Loop-orange)

A Claude Code `/loop` demo that watches a long-running Python task in the background and reports completion the moment `done.txt` appears.

## What This Solves

Long-running tasks are easy to forget when you context-switch. This project shows a simple in-session watch loop: start the work, let Claude Code poll for a completion signal, and get notified when the job is done.

## Architecture

```mermaid
flowchart LR
    A[python long_task.py\nbackground task] --> B[Sleep 120 seconds]
    B --> C[Create done.txt\n"Task Finished!"]
    D[Claude Code /loop 1m] --> E{done.txt exists?}
    E -- No --> D
    E -- Yes --> F[Report completion]
    F --> G[Loop cancelled / clean exit]
```

## Files

| File | Purpose |
|---|---|
| `long_task.py` | Python script that simulates a long-running process |
| `done.txt` | Completion signal file created by `long_task.py` (`Task Finished!`) |
| `README.md` | Case-study documentation and preserved evidence |

## What the Task Does

`long_task.py` performs the following steps:
1. Prints `"Task started. Sleeping for 2 minutes..."`
2. Sleeps for 120 seconds (2 minutes).
3. Writes `"Task Finished!"` into `done.txt`.
4. Prints `"Done! 'done.txt' has been created."`

## How to Run

Run the following exact terminal commands in order:

1. Start Claude Code:
   ```bash
   claude
   ```

2. Start the long-running task:
   ```bash
   python long_task.py
   ```

3. Start the watch loop in Claude Code:
   ```text
   /loop 1m check if done.txt exists and tell me the moment it has
   ```

## Completion & Clean Cancellation (Preserved Evidence)

- **Done looked like:** The watch loop reported that `done.txt` exists and prints `Task Finished!`.
- **Clean cancellation:** The loop and task were cleanly cancelled by clearing the chat and terminating the process to prevent any further automatic polling or background processing.

## Quality / CI

GitHub Actions quality CI (`.github/workflows/ci.yml`) runs on push/PR to `main`/`master` and checks:
- required files exist and are non-empty (including `long_task.py` and `done.txt`)
- UTF-8 decode, no BOM, no NUL bytes, no `U+FFFD`, LF line endings
- lightweight Markdown/YAML sanity
- `python -m py_compile long_task.py`

## Limitations

- Small demo artifact (single local script + completion file), not a production job scheduler.
- `done.txt` is preserved as the completion evidence produced by the demo.

## License

MIT - see [LICENSE](./LICENSE).
