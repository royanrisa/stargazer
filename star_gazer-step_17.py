# === Stage 17: Взвешенный рейтинг ===
# Project: StarGazer
from dataclasses import dataclass


@dataclass(frozen=True)
class WeightedRating:
    """Результат взвешенного рейтинга набора показателей.

    Хранит общий взвешенный балл и исходные показатели с весами,
    чтобы при необходимости можно было воспроизвести расчёт.
    """

    total: float
    components: dict

    def score(self) -> float:
        return self.total

    def top(self, limit: int = 3) -> list:
        return sorted(self.components.items(), key=lambda kv: kv[1], reverse=True)[:limit]


def weighted_rating(values: dict, weights: dict, normalize: bool = False) -> WeightedRating:
    """Вычисляют взвешенную сумму показателей.

    values - словарь показателей вида {имя: значение}.
    weights - словарь весов вида {имя: вес}.
    Показатели без веса получают вес по умолчанию (1.0).
    Показатели без значения пропускаются.

    При normalize=True все значения приводятся к отрезку [0, 100]
    по максимальному значению среди представленных показателей,
    что делает сравнение объектами разных шкал более корректным.

    Возвращают объект WeightedRating с суммой и составом компонентов.
    """
    components = {}
    for name, value in values.items():
        if value is None:
            continue
        weight = weights.get(name, 1.0)
        if normalize:
            max_value = max((v for v in values.values() if v is not None), default=1.0)
            if max_value:
                value = value / max_value * 100
        components[name] = value * weight
    return WeightedRating(total=sum(components.values()), components=components)


def rank_objects(objects: dict, weights: dict, normalize: bool = False) -> list:
    """Сортируют объекты по взвешенному рейтингу.

    objects - словарь {идентификатор: объект} с атрибутами
    rating_values (словарь показателей) и rating_weights (опционально).

    Возвращают список кортежей (идентификатор, объект, балл),
    отсортированный по убыванию балла.
    """
    results = []
    for identifier, obj in objects.items():
        values = getattr(obj, "rating_values", {})
        weights_for_obj = getattr(obj, "rating_weights", weights)
        score = weighted_rating(values, weights_for_obj, normalize).total
        results.append((identifier, obj, score))
    return sorted(results, key=lambda item: item[2], reverse=True)


if __name__ == "__main__":
    demo_objects = {
        "NGC7293": type("Obj", (), {"name": "Галактика Андромеды", "rating_values": {"яркость": 9, "красота": 7, "доступность": 8}, "rating_weights": {"яркость": 1.5, "красота": 1.0, "доступность": 1.0}}),
        "M42": type("Obj", (), {"name": "Туманность Ориона", "rating_values": {"яркость": 6, "красота": 10, "доступность": 9}, "rating_weights": {"яркость": 1.0, "красота": 2.0, "доступность": 1.0}}),
        "M13": type("Obj", (), {"name": "Головное скопление Гиады", "rating_values": {"яркость": 4, "красота": 8, "доступность": 5}, "rating_weights": {"яркость": 1.0, "красота": 2.0, "доступность": 1.0}}),
    }
    for identifier, obj, score in rank_objects(demo_objects):
        print(f"{identifier}: {obj.name} -> {score:.1f}")
