# === Stage 19: Рекомендации ===
# Project: StarGazer
"""StarGazer: рекомендация следующего действия на основе текущего состояния данных.

Модуль самодостаточный. Ожидает данные в виде простых словарей, поэтому
не предполагает наличия каких-либо внешних зависимостей.
"""

import datetime


def _today():
    return datetime.date.today()


def _is_object_observed(object_list, observation_list, name):
    for observation in observation_list:
        if observation.get("object_name") == name:
            return True
    return False


def _days_since(observation_list, object_name):
    target = None
    for observation in observation_list:
        if observation.get("object_name") == object_name:
            try:
                timestamp = datetime.datetime.fromisoformat(
                    observation.get("timestamp", "")
                )
            except (ValueError, TypeError):
                continue
            candidate = timestamp.date()
            if target is None or candidate > target:
                target = candidate
    if target is None:
        return None
    return (_today() - target).days


def _days_since_last_observation(observation_list, object_name):
    interval = _days_since(observation_list, object_name)
    return interval if interval is not None else -1


def recommend_next_action(objects, observations):
    """Формирует рекомендацию следующего действия для журнала наблюдений.

    Параметры
    ---------
    objects : list[dict]
        Список объектов с полями: название, тип, звёздная величина,
        созвездие.
    observations : list[dict]
        Список наблюдений с полями: объект (название), тип,
        звёздная величина, созвездие, дата и время наблюдения.

    Возвращает
    ---------
    dict
        Словарь с полями: рекомендация, детали, дата, приоритет.
    """
    if not observations:
        return {
            "recommendation": "Начните вести журнал наблюдений с любого доступного объекта.",
            "details": "В журнале пока отсутствуют записи наблюдений.",
            "date": _today().isoformat(),
            "priority": "low",
        }

    observed_names = {object["name"] for object in objects}
    unobserved = [
        object["name"]
        for object in objects
        if not _is_object_observed(observations, observations, object["name"])
    ]

    if unobserved:
        return {
            "recommendation": "Наблюдайте ещё не изученные объекты.",
            "details": "Список объектов, которые ещё не наблюдались: "
            + ", ".join(sorted(unobserved)),
            "date": _today().isoformat(),
            "priority": "high",
        }

    best_target = None
    best_days = -1
    for object in objects:
        days = _days_since_last_observation(observations, object["name"])
        if days >= 0 and days > best_days:
            best_days = days
            best_target = object

    if best_target is None:
        return {
            "recommendation": "Продолжайте вести журнал наблюдений.",
            "details": "Все объекты уже наблюдались в текущем журнале.",
            "date": _today().isoformat(),
            "priority": "medium",
        }

    return {
        "recommendation": "Следующим шагом наблюдайте объект "
        + best_target["name"],
        "details": "Последняя запись для этого объекта датирована "
        + _days_since_last_observation(observations, best_target["name"])
        + " днями назад.",
        "date": _today().isoformat(),
        "priority": "medium" if best_days <= 30 else "low",
    }


if __name__ == "__main__":
    sample_objects = [
        {"name": "Сириус", "type": "Звезда", "magnitude": -1.46, "constellation": "Близнецы"},
        {"name": "Бетельгейзе", "type": "Звезда", "magnitude": 0.5, "constellation": "Пояс Ориона"},
        {"name": "M42", "type": "Туманность", "magnitude": 6.0, "constellation": "Орион"},
    ]
    sample_observations = [
        {"object": "Сириус", "type": "Звезда", "magnitude": -1.46, "constellation": "Близнецы", "observation_time": "2023-01-15T21:30"},
        {"object": "Бетельгейзе", "type": "Звезда", "magnitude": 0.5, "constellation": "Пояс Ориона", "observation_time": "2023-01-15T22:00"},
    ]

    suggestion = recommend_next_action(sample_objects, sample_observations)
    print("Рекомендация:", suggestion["recommendation"])
    print("Детали:", suggestion["details"])
    print("Дата:", suggestion["date"])
    print("Приоритет:", suggestion["priority"])
