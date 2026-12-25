"""Summarize failed authentication events by user in fixed UTC time windows."""
import argparse
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

def analyze(lines, threshold=5, window_minutes=15):
    if threshold < 1 or window_minutes < 1:
        raise ValueError("threshold and window must be positive")
    outcomes = Counter(); failures = Counter(); malformed = 0
    step = window_minutes * 60
    for line in lines:
        if not line.strip(): continue
        try:
            row = json.loads(line)
            if not isinstance(row, dict): raise ValueError()
            ts = datetime.fromisoformat(row["timestamp"].replace("Z","+00:00"))
            if ts.tzinfo is None: raise ValueError()
            user = row["user"]; outcome = row["outcome"]
            if not isinstance(user, str) or not user.strip() or outcome not in ("success","failure"):
                raise ValueError()
            outcomes[outcome] += 1
            if outcome == "failure":
                bucket = int(ts.timestamp()) // step * step
                failures[user, bucket] += 1
        except (ValueError, TypeError, KeyError, AttributeError, OverflowError):
            malformed += 1
    alerts = [{"user":u, "window_start_utc":datetime.fromtimestamp(t, timezone.utc).isoformat(), "failed_attempts":n}
              for (u,t),n in sorted(failures.items()) if n>=threshold]
    return {"outcomes":dict(outcomes), "malformed_records":malformed, "threshold":threshold,
            "window_minutes":window_minutes, "alerts":alerts}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("log")
    p.add_argument("--threshold",type=int,default=5); p.add_argument("--window-minutes",type=int,default=15)
    a=p.parse_args()
    try:
        with Path(a.log).open(encoding="utf-8") as f:
            print(json.dumps(analyze(f,a.threshold,a.window_minutes),indent=2))
    except (OSError,ValueError) as e: p.exit(2,f"error: {e}\n")
if __name__=="__main__": main()
