# === Stage 18: Видимость объекта ===
# Project: StarGazer
import math

# Пороговые звёздные величины, характерные для данного оборудования/глаза
# (чем меньше число m, тем ярче объект).
THRESHOLDS = {
    "naked_eye": 6.0,   # невооружённым глазом
    "small_scope": 10.0, # небольшой телескоп
    "medium_scope": 14.0, # средний телескоп
}

# Классификация объектов по типу.
OBJECT_TYPES = ("star", "planet", "deep_sky_object", "cluster", "nebula")


def magnitude_is_visible(magnitude, threshold):
    """Возвращает True, если объект с данной звёздной величиной виден."""
    return magnitude <= threshold


def sky_condition_rating(clarity, transparency, humidity):
    """Оценивает качество неба по 5-балльной шкале.

    clarity    - прозрачность воздуха (0..1)
    transparency - чистота неба (0..1)
    humidity   - влажность (0..1)
    """
    score = 0
    score += clarity * 2.0
    score += transparency * 2.0
    # влажность ухудшает видимость тусклых объектов
    score -= humidity * 1.0
    score = max(0.0, min(5.0, score))
    return round(score, 1)


def rating_label(rating):
    """Преобразует числовую оценку в словесную."""
    if rating >= 4.5:
        return "отличные"
    if rating >= 3.5:
        return "хорошие"
    if rating >= 2.5:
        return "средние"
    if rating >= 1.5:
        return "слабые"
    return "плохие"


def assess_visibility(magnitude, clarity, transparency, humidity,
                      equipment="naked_eye"):
    """Оценивает видимость объекта по звёздной величине и условиям неба.

    Возвращает словарь с оценкой видимости и качеством неба.
    """
    threshold = THRESHOLDS.get(equipment)
    if threshold is None:
        raise ValueError("Неизвестное оборудование: " + str(equipment))

    visible = magnitude_is_visible(magnitude, threshold)
    rating = sky_condition_rating(clarity, transparency, humidity)

    return {
        "equipment": equipment,
        "threshold": threshold,
        "magnitude": magnitude,
        "visible": visible,
        "sky_rating": rating,
        "sky_label": rating_label(rating),
    }


def summary(result):
    """Краткое текстовое описание результата оценки."""
    if result["visible"]:
        visibility = "виден"
    else:
        visibility = "сложно наблюдается"
    return (
        "Объект видимостью " + str(result["magnitude"])
        + " на оборудовании '" + result["equipment"] + "'"
        + " " + visibility + ". "
        + "Качество неба: " + result["sky_label"]
        + " (" + str(result["sky_rating"]) + "/5)."
    )
