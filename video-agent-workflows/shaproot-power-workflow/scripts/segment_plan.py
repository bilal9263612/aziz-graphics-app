#!/usr/bin/env python3
"""Split a requested duration into Seedance segments of max 10 seconds.

Usage:
  python3 scripts/segment_plan.py 30
  python3 scripts/segment_plan.py 90s
  python3 scripts/segment_plan.py 3m
  python3 scripts/segment_plan.py 2m30s
"""

import json
import math
import re
import sys


def parse_duration(value: str) -> int:
    value = value.strip().lower().replace(" ", "")
    if value.isdigit():
        return int(value)
    total = 0
    matched = False
    for amount, unit in re.findall(r"(\d+)(m|s|sec|secs|second|seconds|min|mins|minute|minutes)", value):
        matched = True
        amount = int(amount)
        if unit.startswith("m"):
            total += amount * 60
        else:
            total += amount
    if not matched or total <= 0:
        raise ValueError("Use duration like 30, 90s, 3m, or 2m30s")
    return total


def segment_plan(total_seconds: int, max_segment: int = 10):
    count = math.ceil(total_seconds / max_segment)
    base = total_seconds // count
    remainder = total_seconds % count
    segments = []
    start = 0
    for index in range(count):
        duration = base + (1 if index < remainder else 0)
        segments.append({
            "segment": index + 1,
            "start_second": start,
            "end_second": start + duration,
            "duration_seconds": duration,
        })
        start += duration
    return segments


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/segment_plan.py 30|90s|3m|2m30s", file=sys.stderr)
        return 2
    total = parse_duration(sys.argv[1])
    print(json.dumps({
        "total_seconds": total,
        "aspect_ratio": "9:16",
        "max_segment_seconds": 10,
        "segments": segment_plan(total),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
