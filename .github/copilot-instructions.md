<!--
Short, actionable instructions to help an AI coding agent be immediately productive
in this repository. Keep changes minimal and reference the files below when
modifying behavior that affects detection, simulation, or responses.
-->

# Ransomware Pre-Detector — Copilot Instructions

- Purpose: help an AI agent understand the runtime, dataflow, and where to
  safely change detection logic.

- Quick start (run locally):
  - Start the detector: `python main.py` (run from repo root).
  - Simulate an attack in a separate shell: `cd test_files && python simulate_attack.py`.

- Key modules and responsibilities:
  - `main.py`: orchestrates the monitoring loop, builds initial entropy
    baseline, calls `count_changes`, computes `entropy_change`, and calls
    `calculate_risk` and `respond`.
  - `entropy.py`: `file_entropy(path)` reads up to the first 2048 bytes and
    computes Shannon entropy. Returns `0` on error — code relies on this
    behavior.
  - `monitor.py`: `count_changes(directory)` snapshots file mtimes and
    returns the number of new/modified files since the last call. Uses a
    module-global `previous_snapshot` and overwrites it on each invocation.
  - `intent_engine.py`: `calculate_risk(file_rate, entropy_change)` is a
    simple scoring function (thresholds: file_rate >5/>10 and entropy_change
    >0.5); change here to tune sensitivity.
  - `responder.py`: `respond(risk)` writes a `LOCKDOWN.flag` file in the
    repo root and returns `True` when `risk >= 50` — this file is used as
    an out-of-band signal to stop/simulate lockdown.

- Dataflow & important details:
  - The monitoring loop polls every `0.1s` (see `main.py`). `simulate_attack.py`
    uses `0.05s` sleeps; these values are intentionally fast for demonstrations.
  - Entropy change is computed by summing absolute differences between the
    current entropy and the baseline recorded at startup (existing files only).
  - IPC between processes uses the filesystem: `LOCKDOWN.flag` indicates
    lockdown. `simulate_attack.py` expects `LOCKDOWN.flag` to be at `../LOCKDOWN.flag`
    when executed from `test_files` — run the simulator from inside `test_files`.

- Conventions & gotchas agents should know:
  - No external dependencies; standard library only. There is no
    `requirements.txt` or packaging. Edit code and run directly with Python 3.8+.
  - `file_entropy` reads only 2048 bytes — it intentionally estimates
    entropy quickly; do not change this without considering performance.
  - `monitor.count_changes` relies exclusively on `os.path.getmtime` — it
    may miss content-only changes that do not update mtime on some platforms.
  - The first call to `count_changes` will treat existing files as "changes"
    because `previous_snapshot` starts empty; `main.py` seeds a separate
    `baseline_entropy` but does not seed `monitor.previous_snapshot`.

- Testing & debug tips:
  - Reproduce locally with two terminals: `python main.py` and
    `cd test_files && python simulate_attack.py`.
  - To see logs in real time, run `python -u main.py` (unbuffered stdout).
  - Stop conditions: detecting responder -> `LOCKDOWN.flag` created, or Ctrl-C.

- Where to change detection behavior safely:
  - Modify thresholds in `intent_engine.calculate_risk` to tune sensitivity.
  - If increasing content analysis, update `entropy.file_entropy` and
    ensure performance by limiting bytes read or sampling.
  - If you change the `LOCKDOWN.flag` behavior, update `test_files/simulate_attack.py`
    to match how the simulator checks for the flag (it assumes the simulator
    runs from inside `test_files`).

- Files to inspect quickly:
  - [main.py](main.py)
  - [entropy.py](entropy.py)
  - [monitor.py](monitor.py)
  - [intent_engine.py](intent_engine.py)
  - [responder.py](responder.py)
  - [test_files/simulate_attack.py](test_files/simulate_attack.py)

If any of these descriptions are unclear or you want more detail (for
example a suggested unit-test harness or safer shutdown flow), tell me which
part to expand and I will iterate.
