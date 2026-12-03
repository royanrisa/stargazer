# === Stage 15: Сравнение периодов ===
# Project: StarGazer
from dataclasses import dataclass
from datetime import datetime, date

ObservationCondition = "clear"


@dataclass
class ObservationPeriod:
    start: datetime
    end: datetime
    visibility: float
    humidity: float
    temperature: float
    wind_speed: float
    seeing: float

    @property
    def duration_hours(self) -> float:
        return (self.end - self.start).total_seconds() / 3600.0

    @property
    def total_score(self) -> float:
        score = self.visibility
        score += max(0.0, 1.0 - self.humidity)
        score += max(0.0, 1.0 - self.temperature / 100.0)
        score += max(0.0, 1.0 - self.wind_speed / 50.0)
        score += self.seeing
        return score

    def compare(self, other: "ObservationPeriod") -> dict:
        return {
            "period": {
                "self": self,
                "other": other,
            },
            "duration": {
                "self": self.duration_hours,
                "other": other.duration_hours,
            },
            "total_score": {
                "self": self.total_score,
                "other": other.total_score,
            },
            "visibility": {
                "self": self.visibility,
                "other": other.visibility,
            },
            "humidity": {
                "self": self.humidity,
                "other": other.humidity,
            },
            "temperature": {
                "self": self.temperature,
                "other": other.temperature,
            },
            "wind_speed": {
                "self": self.wind_speed,
                "other": other.wind_speed,
            },
            "seeing": {
                "self": self.seeing,
                "other": other.seeing,
            },
        }


def compare_periods(periods) -> dict:
    if len(periods) != 2:
        raise ValueError("Compare function requires exactly two periods")
    return periods[0].compare(periods[1])


def best_period(periods) -> ObservationPeriod:
    if not periods:
        raise ValueError("Cannot compare empty list of periods")
    return max(periods, key=lambda p: p.total_score)


def worst_period(periods) -> ObservationPeriod:
    if not periods:
        raise ValueError("Cannot compare empty list of periods")
    return min(periods, key=lambda p: p.total_score)


def average_period(periods) -> ObservationPeriod:
    if not periods:
        raise ValueError("Cannot average empty list of periods")
    count = len(periods)
    return ObservationPeriod(
        start=periods[0].start,
        end=periods[0].end,
        visibility=sum(p.visibility for p in periods) / count,
        humidity=sum(p.humidity for p in periods) / count,
        temperature=sum(p.temperature for p in periods) / count,
        wind_speed=sum(p.wind_speed for p in periods) / count,
        seeing=sum(p.seeing for p in periods) / count,
    )
