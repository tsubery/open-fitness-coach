#!/usr/bin/env python3
"""Weighted sampling of eligible exercises. Standard library only."""
import argparse
import json
import math
import random
from datetime import date
from pathlib import Path

DEFAULT_POLICY = {
    "default_priority": 5,
    "weekly_recency_multiplier": 1.5,
    "never_performed_days": 7,
}


def read_json(path):
    return json.loads(path.read_text())


def log_weight(priority, days, multiplier=1.5):
    """Log of priority * multiplier ** (days / 7).

    Sampling works in log space because the weight grows without bound for
    long-neglected exercises and would overflow a float after a few years.
    """
    if not 1 <= priority <= 10:
        raise ValueError(f"priority must be 1-10, got {priority}")
    if days < 0:
        raise ValueError(f"days since last performed is negative: {days}")
    if multiplier < 1:
        raise ValueError(f"weekly recency multiplier must be >= 1, got {multiplier}")
    return math.log(priority) + days / 7 * math.log(multiplier)


def weight(priority, days, multiplier=1.5):
    return math.exp(log_weight(priority, days, multiplier))


def load_policy(root):
    path = root / "configuration" / "selection-policy.json"
    policy = dict(DEFAULT_POLICY)
    if path.exists():
        policy.update(read_json(path))
    return policy


def last_performed(root, today):
    """Most recent date each exercise has a completed set, ignoring future logs."""
    last = {}
    for path in sorted((root / "daily-logs").glob("*.json")):
        doc = read_json(path)
        day = date.fromisoformat(doc["date"])
        if day > today:
            continue
        for session in doc["sessions"]:
            if session["status"] in ("planned", "cancelled"):
                continue
            for logged_set in session["sets"]:
                exercise_id = logged_set.get("exercise_id")
                if exercise_id is None:
                    continue
                last[exercise_id] = max(day, last.get(exercise_id, day))
    return last


def location_equipment(root, location_id):
    path = root / "locations" / f"{location_id}.json"
    if not path.exists():
        raise ValueError(f"no location file {path}")
    return set(read_json(path)["equipment"])


def equipment_available(requirements, available):
    """Every requirement must be met; a nested list is met by any one of its tags."""
    for requirement in requirements:
        options = [requirement] if isinstance(requirement, str) else requirement
        if not available.intersection(options):
            return False
    return True


def eligible_exercises(root, today, category, exclude, policy, equipment=None):
    last = last_performed(root, today)
    eligible = []
    for path in sorted((root / "exercise-pool").glob("*.json")):
        exercise = read_json(path)
        if not exercise.get("enabled", True):
            continue
        if category not in exercise["categories"] or exercise["id"] in exclude:
            continue
        if equipment is not None and not equipment_available(exercise.get("equipment", []), equipment):
            continue
        performed = last.get(exercise["id"])
        if performed is None:
            days = policy["never_performed_days"]
        else:
            days = (today - performed).days
        priority = exercise.get("priority", policy["default_priority"])
        eligible.append({
            "id": exercise["id"],
            "name": exercise["name"],
            "priority": priority,
            "days_since_last_performed": days,
            "last_performed": performed.isoformat() if performed else None,
            "log_weight": log_weight(priority, days, policy["weekly_recency_multiplier"]),
        })
    return eligible


def sample_without_replacement(candidates, count, rng):
    remaining = list(candidates)
    chosen = []
    while remaining and len(chosen) < count:
        # Subtracting the peak keeps exp() in range without changing the ratios.
        peak = max(c["log_weight"] for c in remaining)
        weights = [math.exp(c["log_weight"] - peak) for c in remaining]
        index = rng.choices(range(len(remaining)), weights=weights)[0]
        chosen.append(remaining.pop(index))
    return chosen


def choose(root, today, category, count, exclude=(), seed=None, location=None):
    root = Path(root)
    policy = load_policy(root)
    equipment = location_equipment(root, location) if location else None
    candidates = eligible_exercises(root, today, category, set(exclude), policy, equipment)
    return sample_without_replacement(candidates, count, random.Random(seed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", help="the athlete's fitness/coach directory")
    parser.add_argument("--date", required=True, type=date.fromisoformat)
    parser.add_argument("--category", required=True)
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--exclude", nargs="*", default=[], help="exercise IDs to skip")
    parser.add_argument("--location", help="location ID; skips exercises its equipment can't support")
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    if args.count < 1:
        parser.error("count must be positive")
    result = choose(args.root, args.date, args.category, args.count, args.exclude, args.seed, args.location)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
