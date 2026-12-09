# Interruptible Voice Review Agent

A local demonstration of cancelling an in-progress response when a caller interrupts and creating one durable human-review case for a simulated ledger timeout.

## Tech stack

- Python 3.10+
- `asyncio` for cancellable response streaming
- SQLite through Python's standard-library `sqlite3` module for the review queue

## Run

From this project folder:

```powershell
python demo.py
```

## Verified result

The demo emitted one response chunk, cancelled the pending text chunks when interrupted, and recorded one review case despite a repeated handoff. The run passed, as did `python -m compileall -q demo.py`.

Actual captured terminal output: [demo/demo-output.txt](demo/demo-output.txt).

## Scope

The response stream consists of text chunks. The ledger timeout is simulated. No microphone, speech recognition, speech synthesis, live telephony, or payment provider is connected.
