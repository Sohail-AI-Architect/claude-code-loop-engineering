# Rehearsal Drill: Routines One-Off Schedule Simulation

## Overview

This project simulates the behavior of GitHub Actions Routines' one-off schedule feature, which is documented as unavailable on this account (see Project 6 for access constraints).

## The Limitation

Routines' one-off `schedule` feature requires elevated GitHub Actions permissions that are currently disabled on this account. This means:
- The feature cannot fire itself at a specified future time
- No automatic trigger can be set up through Routines' UI
- The workflow must be manually invoked instead

## The Simulation

To work around this limitation, we use `workflow_dispatch` as the closest local stand-in:

```yaml
on:
  workflow_dispatch:
```

This allows a person to manually click the **Run workflow** button on GitHub's Actions tab to fire the workflow on-demand, simulating what a one-off scheduled run would do when Routines become available.

## What This Simulation Cannot Reproduce

- **True autonomous scheduling**: The workflow will not fire itself at 2:00 AM (or any future time). It requires manual intervention.
- **Time-based triggering**: `workflow_dispatch` is event-driven, not time-driven.
- **User-invisible automation**: The person running it must actively visit GitHub and click the button.

## Drill Purpose

This rehearsal demonstrates:
1. **First required run**: The workflow succeeds and creates/updates the summary on the `claude/summary` branch.
2. **Second required run**: The workflow deliberately fails (reads non-existent `yesterday-log.txt`), simulating error handling and retry scenarios.

Both runs are manually triggered by a person, but the workflow logic itself behaves exactly as it would under a true Routine's schedule.
