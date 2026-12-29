"""Replay synthetic authentication events without cloud services or dependencies."""

import argparse
import json
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from pathlib import Path

THRESHOLD = 5
WINDOW = timedelta(minutes=15)


def load_events(path):
    events = {}
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
            event_id = row["event_id"]
            account = row["account"]
            outcome = row["outcome"]
            timestamp = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
            if not all(isinstance(value, str) and value for value in (event_id, account, outcome)):
                raise ValueError("event_id, account, and outcome must be nonempty strings")
            if timestamp.utcoffset() is None or outcome not in {"failure", "success"}:
                raise ValueError("timestamp needs a timezone and outcome must be failure or success")
            event = (timestamp.astimezone(timezone.utc), event_id, account, outcome)
            if event_id in events and events[event_id] != event:
                raise ValueError("conflicting records share an event ID")
            events[event_id] = event
        except (AttributeError, KeyError, TypeError, ValueError) as error:
            raise ValueError(f"line {line_number}: {error}") from error
    return sorted(events.values())


def detect(events):
    windows = defaultdict(deque)
    for timestamp, _, account, outcome in events:
        if outcome != "failure":
            continue
        recent = windows[account]
        while recent and timestamp - recent[0] > WINDOW:
            recent.popleft()
        recent.append(timestamp)
        if len(recent) == THRESHOLD:
            yield timestamp, account, len(recent)
            recent.clear()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("events", type=Path, help="path to a synthetic JSONL event file")
    args = parser.parse_args()
    try:
        for timestamp, account, count in detect(load_events(args.events)):
            utc = timestamp.isoformat().replace("+00:00", "Z")
            print(f"{utc}  repeated-sign-in-failures  account={account}  failures={count}")
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()
