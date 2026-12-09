# Interruptible Voice Review Agent

Streaming chunks, cancellation on interruption, and durable human handoff for a simulated ledger timeout.

## Run and verify

Use Python 3.10 or newer. From this folder run:

```powershell
python demo.py
```

The default run uses the Python standard library and synthetic data. It raises an error if a check fails.

## Verified demo output

```text
Agent: Checking your payment.
Caller interrupted. Pending response chunks cancelled.
Human review queue: [('DEMO-CALL-001', 'ledger timeout')]
PASS: interruption stopped output and repeated timeout created one review case
```

## Scope

The stream emits text chunks to demonstrate interruption handling. No microphone, speech synthesis, or live telephony is connected.

## Publish

Follow [COPILOT_HANDOFF.md](COPILOT_HANDOFF.md).
