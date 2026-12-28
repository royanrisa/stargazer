# === Stage 25: Карточка записи ===
# Project: StarGazer
from datetime import datetime


def render_object_card(obj, observations):
    """Формирует компактную карточку объекта с вложенными наблюдениями."""
    lines = []
    lines.append(f"Объект: {obj['name']}")
    lines.append(f"Тип: {obj['type']}")
    lines.append(f"Созвездие: {obj['constellation']}")
    lines.append(f"Светимость: {obj['magnitude']}")
    lines.append("")

    if observations:
        lines.append("Наблюдения:")
        for obs in observations:
            date = obs.get("date")
            date_str = date.isoformat() if isinstance(date, datetime) else str(date)
            lines.append(f"  • {date_str} — {obs.get('conditions', '—')}")
            lines.append(f"    {obs.get('equipment', '—')}")
    else:
        lines.append("Наблюдений: нет")

    return "\n".join(lines)


if __name__ == "__main__":
    sample_object = {
        "name": "M42",
        "type": "Туманность",
        "constellation": "Орион",
        "magnitude": 4.0,
    }

    sample_observations = [
        {
            "date": datetime(2024, 1, 15, 21, 30),
            "conditions": "Прозрачно, видимость 2/2",
            "equipment": "150/750 + OIII",
        },
        {
            "date": datetime(2024, 2, 3, 20, 0),
            "conditions": "Облачно",
            "equipment": "150/750",
        },
    ]

    print(render_object_card(sample_object, sample_observations))
