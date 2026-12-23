"""Thinking Forward AI Value Index. Pure Python, no I/O on import."""
import argparse
import csv
import json
from pathlib import Path
from typing import NamedTuple

FIELDS = ("Financial impact", "Implementation complexity", "Data readiness",
          "Time to value", "Regulatory risk", "Scalability")
WEIGHTS = (30, 15, 15, 15, 15, 10)
REVERSE = {"Implementation complexity", "Regulatory risk"}


class Result(NamedTuple):
    score: float
    contributions: dict[str, float]


def score(ratings: dict[str, int]) -> Result:
    """Score exactly six integer ratings. Higher time-to-value means faster feedback."""
    if set(ratings) != set(FIELDS):
        raise ValueError("Expected exactly these ratings: " + ", ".join(FIELDS))
    parts = {}
    for key, weight in zip(FIELDS, WEIGHTS, strict=True):
        raw = ratings[key]
        if type(raw) is not int or raw not in (1, 2, 3):
            raise ValueError(f"{key} must be an integer from 1 to 3")
        value = 4 - raw if key in REVERSE else raw
        parts[key] = (value - 1) * weight / 2
    return Result(sum(parts.values()), parts)


def verify(path: Path) -> int:
    """Check all published scores in a CSV file."""
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            key = row["id"]
            if not key or key in seen:
                raise ValueError("Missing or repeated workflow ID")
            seen.add(key)
            calculated = score({f: int(row[f]) for f in FIELDS})
            if calculated.score != float(row["index"]):
                raise ValueError(f"Score mismatch for {key}")
    if not seen:
        raise ValueError("No input rows")
    return len(seen)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    group = cli.add_mutually_exclusive_group(required=True)
    group.add_argument("--ratings", nargs=6, type=int, help=", ".join(FIELDS))
    group.add_argument("--check", type=Path, help="Verify an exported index.csv")
    args = cli.parse_args()
    try:
        if args.check:
            print(f"Verified {verify(args.check)} workflows")
        else:
            print(json.dumps(score(dict(zip(FIELDS, args.ratings, strict=True)))._asdict(), indent=2))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        cli.error(str(exc))
