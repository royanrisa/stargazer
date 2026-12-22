# === Stage 22: Импорт из JSON ===
# Project: StarGazer
import json


class InvalidObservationError(Exception):
    pass


def _validate_object(obj):
    if not isinstance(obj, dict):
        raise InvalidObservationError("объект должен быть словарём")
    required = ("название", "тип", "звёздная_величина", "созвездие")
    for key in required:
        if key not in obj:
            raise InvalidObservationError(f"объект '{obj.get('название', 'безымянный')}' не содержит поле '{key}'")
    if not isinstance(obj["название"], str) or not obj["название"].strip():
        raise InvalidObservationError("название должно быть непустой строкой")
    if not isinstance(obj["тип"], str) or not obj["тип"].strip():
        raise InvalidObservationError("тип должен быть непустой строкой")
    if not isinstance(obj["созвездие"], str) or not obj["созвездие"].strip():
        raise InvalidObservationError("созвездие должно быть непустой строкой")
    try:
        magnitude = float(obj["звёздная_величина"])
    except (TypeError, ValueError):
        raise InvalidObservationError(f"звёздная величина '{obj.get('звёздная_величина')}' не является числом")
    if magnitude < -30 or magnitude > 30:
        raise InvalidObservationError(f"звёздная величина {magnitude} вне допустимого диапазона")
    return obj["название"], obj["тип"], magnitude, obj["созвездие"]


def _validate_observation(obs, object_name):
    if not isinstance(obs, dict):
        raise InvalidObservationError("наблюдение должно быть словарём")
    for key in ("дата", "время", "камера", "телескоп", "погода"):
        if key not in obs:
            raise InvalidObservationError(f"наблюдение '{object_name}' не содержит поле '{key}'")
    if not isinstance(obs["дата"], str) or not obs["дата"].strip():
        raise InvalidObservationError("дата должна быть непустой строкой")
    if not isinstance(obs["время"], str) or not obs["время"].strip():
        raise InvalidObservationError("время должно быть непустой строкой")
    if not isinstance(obs["погода"], str) or not obs["погода"].strip():
        raise InvalidObservationError("погода должна быть непустой строкой")
    return obs


def import_observations(json_string):
    accepted = []
    rejected = []
    if not isinstance(json_string, str):
        raise InvalidObservationError("входные данные должны быть строкой JSON")
    try:
        data = json.loads(json_string)
    except json.JSONDecodeError as exc:
        raise InvalidObservationError(f"неверный JSON: {exc}")

    if isinstance(data, dict):
        items = data.get("объекты")
        if items is None:
            raise Invalid
