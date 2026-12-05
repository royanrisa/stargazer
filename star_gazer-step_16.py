# === Stage 16: Ключевые метрики ===
# Project: StarGazer
from collections import defaultdict
from datetime import datetime


def _mean_mag(values):
    return round(sum(values) / len(values), 2) if values else 0.0


def _max_mag(values):
    return round(max(values), 2) if values else 0.0


def _min_mag(values):
    return round(min(values), 2) if values else 0.0


def _count_by(items):
    return {key: len(group) for key, group in defaultdict(list, **{k: v for k, v in items})}


def _count_by_type(records):
    counts = defaultdict(int)
    for record in records:
        for obj in record.get("objects", []):
            counts[obj.get("type")] += 1
    return dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))


def _count_by_constellation(records):
    counts = defaultdict(int)
    for record in records:
        for obj in record.get("objects", []):
            counts[obj.get("constellation")] += 1
    return dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))


def _count_by_date(records):
    counts = defaultdict(int)
    for record in records:
        counts[record.get("date", "unknown")] += 1
    return dict(sorted(counts.items()))


def _total_records(records):
    return len(records)


def _total_objects(records):
    return sum(len(record.get("objects", [])) for record in records)


def _magnitude_stats(records):
    all_mags = []
    for record in records:
        for obj in record.get("objects", []):
            all_mags.append(obj.get("magnitude"))
    return {"min": _min_mag(all_mags), "max": _max_mag(all_mags), "mean": _mean_mag(all_mags)}


def _session_count(records):
    return len(records)


def _observation_count(records):
    return sum(record.get("observation_count", 0) for record in records)


def _calculate_metrics(records):
    return {
        "total_records": _total_records(records),
        "total_objects": _total_objects(records),
        "magnitude_stats": _magnitude_stats(records),
        "by_type": _count_by_type(records),
        "by_constellation": _count_by_constellation(records),
        "by_date": _count_by_date(records),
        "session_count": _session_count(records),
        "observation_count": _observation_count(records),
    }


def _print_metrics(metrics):
    total = metrics["total_objects"]
    total_records = metrics["total_records"]
    print("=" * 40)
    print("СТАРГЕЙЗЕР: ключевые метрики журнала")
    print("=" * 40)
    print(f"Наблюдений (сессий): {metrics['session_count']}")
    print(f"Записей в журнале: {total_records}")
    print(f"Наблюдений объектов: {metrics['observation_count']}")
    print(f"Уникальных объектов: {total}")
    mags = metrics["magnitude_stats"]
    print(f"Звёздная величина: от {mags['min']} до {mags['max']}, "
          f"средняя {mags['mean']}")
    print("-" * 40)
    print("По типу объектов:")
    for obj_type, count in metrics["by_type"].items():
        print(f"  {obj_type}: {count}")
    print("-" * 40)
    print("По созвездиям:")
    for constellation, count in metrics["by_constellation"].items():
        print(f"  {constellation}: {count}")
    print("-" * 40)
    print("По датам:")
    for date_value, count in metrics["by_date"].items():
        print(f"  {date_value}: {count}")
    print("=" * 40)


def calculate_and_print_metrics(records):
    metrics = _calculate_metrics(records)
    _print_metrics(metrics)
    return metrics
