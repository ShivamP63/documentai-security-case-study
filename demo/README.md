# Offline detection demo

This standard-library Python demo replays a synthetic authentication log. It alerts on **five distinct failed sign-ins for the same account within 15 minutes**, ordering by event time and counting each event ID once.

The fixture includes shuffled records, a duplicate event, an account below threshold, and a later successful sign-in. The evaluator reads a local file and makes no network calls.

## Run it

Run this from the repository root with Python 3.10 or newer.

```bash
python demo/replay.py demo/synthetic-events.jsonl
```

The fixture produces one alert.

```text
2026-01-01T12:08:00Z  repeated-sign-in-failures  account=lab-account-17  failures=5
```

## Triage prompts

1. Check whether the failures are followed by a successful sign-in.
2. Compare the timing with expected user activity and any trusted device or source information in the incident evidence.
3. Record the confidence, related evidence, and response decision. Keep the threshold alert separate from a conclusion about compromise.

[Read the engineering case study](../docs/case-study.md)
