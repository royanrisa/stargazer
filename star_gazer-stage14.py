# === Stage 14: Серии по дням ===
# Project: StarGazer
from collections import Counter


def _group_consecutive(records):
    ordered = sorted(records, key=lambda rec: rec["date"])
    groups = []
    current = []
    for record in ordered:
        if current and (record["date"] - current[-1]["date"]).days == 1:
            current.append(record)
        else:
            if current:
                groups.append(current)
            current = [record]
    if current:
        groups.append(current)
    return groups


def find_observation_series(records, action=None, minimum_length=1):
    filtered = records if action is None else [
        rec for rec in records if rec.get("action") == action
    ]
    if not filtered:
        return []
    grouped = _group_consecutive(filtered)
    result = [group for group in grouped if len(group) >= minimum_length]
    return result


def summarize_series(records, action=None):
    filtered = records if action is None else [
        rec for rec in records if rec.get("action") == action
    ]
    grouped = _group_consecutive(filtered)
    if not grouped:
        return []
    lengths = [len(group) for group in grouped]
    counts = Counter(lengths)
    longest = max(counts, key=counts.get)
    return {
        "total_records": len(filtered),
        "total_series": len(grouped),
        "longest_series": longest,
        "series_length_distribution": dict(sorted(counts.items())),
    }


def longest_streak(records, action=None):
    filtered = records if action is None else [
        rec for rec in records if rec.get("action") == action
    ]
    grouped = _group_consecutive(filtered)
    if not grouped:
        return None
    longest = max(grouped, key=len)
    return longest
