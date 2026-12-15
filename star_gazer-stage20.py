# === Stage 20: Сериализация ===
# Project: StarGazer
import json
from dataclasses import dataclass, field, asdict

FORMAT_VERSION = 1


@dataclass
class Observation:
    name: str
    target_name: str
    date: str
    conditions: dict = field(default_factory=dict)
    equipment: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {
            "format_version": FORMAT_VERSION,
            "type": "observation",
            "name": self.name,
            "target_name": self.target_name,
            "date": self.date,
            "conditions": self.conditions,
            "equipment": self.equipment,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Observation":
        if data.get("format_version") != FORMAT_VERSION:
            raise ValueError(
                f"Unsupported format version: {data.get('format_version')}"
            )
        if data.get("type") != "observation":
            raise ValueError(f"Expected observation, got {data.get('type')}")
        return cls(
            name=data["name"],
            target_name=data["target_name"],
            date=data["date"],
            conditions=data.get("conditions", {}),
            equipment=data.get("equipment", {}),
        )


@dataclass
class Target:
    name: str
    type: str
    magnitude: float
    constellation: str

    def to_dict(self) -> dict:
        return {
            "format_version": FORMAT_VERSION,
            "type": "target",
            "name": self.name,
            "type": self.type,
            "magnitude": self.magnitude,
            "constellation": self.constellation,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Target":
        if data.get("format_version") != FORMAT_VERSION:
            raise ValueError(
                f"Unsupported format version: {data.get('format_version')}"
            )
        if data.get("type") != "target":
            raise ValueError(f"Expected target, got {data.get('type')}")
        return cls(
            name=data["name"],
            type=data["type"],
            magnitude=data["magnitude"],
            constellation=data["constellation"],
        )


def serialize_targets(targets: list) -> list:
    return [t.to_dict() for t in targets]


def serialize_observations(observations: list) -> list:
    return [o.to_dict() for o in observations]


def deserialize_targets(data: list) -> list:
    return [Target.from_dict(item) for item in data]


def deserialize_observations(data: list) -> list:
    return [Observation.from_dict(item) for item in data]


def serialize_targets_json(targets: list) -> str:
    return json.dumps(serialize_targets(targets), ensure_ascii=False, indent=2)


def deserialize_targets_json(text: str) -> list:
    return deserialize_targets(json.loads(text))


def serialize_observations_json(observations: list) -> str:
    return json.dumps(serialize_observations(observations), ensure_ascii=False, indent=2)


def deserialize_observations_json(text: str) -> list:
    return deserialize_observations(json.loads(text))
