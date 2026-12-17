# === Stage 21: Экспорт в JSON ===
# Project: StarGazer
import json


def serialize_object(obj):
    return {
        "name": obj["name"],
        "type": obj["type"],
        "magnitude": obj["magnitude"],
        "constellation": obj["constellation"],
    }


def serialize_observation(obs):
    return {
        "id": obs["id"],
        "object": serialize_object(obs["object"]),
        "date": obs["date"],
        "conditions": obs["conditions"],
        "equipment": obs["equipment"],
    }


def export_to_json(records, indent=2, sort_keys=True):
    serializable = [serialize_observation(r) for r in records]
    return json.dumps(serializable, indent=indent, sort_keys=sort_keys, ensure_ascii=False)


if __name__ == "__main__":
    sample = [
        {
            "id": 1,
            "object": {"name": "M31", "type": "Galaxy", "magnitude": 3.44, "constellation": "Andromeda"},
            "date": "2024-03-15",
            "conditions": {"seeing": "2.5arcsec", "transparency": "Good", "sky_brightness": "Dark"},
            "equipment": {"telescope": "80mm refractor", "camera": "DSLR"},
        },
        {
            "id": 2,
            "object": {"name": "Venus", "type": "Planet", "magnitude": -4.1, "constellation": "Sagittarius"},
            "date": "2024-03-16",
            "conditions": {"seeing": "3arcsec", "transparency": "Fair", "sky_brightness": "Light"},
            "equipment": {"telescope": "150mm Newton", "camera": "None"},
        },
    ]

    output = export_to_json(sample)
    print(output)
