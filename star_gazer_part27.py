# === Stage 27: Настройки приложения ===
# Project: StarGazer
import copy

DEFAULT_SETTINGS = {
    "theme": "dark",
    "language": "ru",
    "units": "arcmin",
    "temperature_scale": "celsius",
    "seeing_scale": "arcsec",
    "transparency_scale": "percent",
    "moon_phase_scale": "percent",
    "wind_speed_scale": "kmh",
    "altitude_scale": "degrees",
    "show_grid": True,
    "show_coords": True,
    "auto_save": True,
    "save_interval_minutes": 60,
    "default_magnification": 100,
    "default_focus": "infinity",
    "max_objects_per_page": 50,
    "notifications_enabled": False,
    "sound_enabled": True,
    "backup_on_exit": True,
    "seeing_threshold_good": 2.0,
    "seeing_threshold_poor": 5.0,
    "transparency_threshold_good": 70,
    "transparency_threshold_poor": 30,
}

ALLOWED_THEMES = {"light", "dark", "system"}
ALLOWED_LANGUAGES = {"ru", "en", "de", "fr"}
ALLOWED_UNIT_SYSTEMS = {"arcmin", "arcsec", "degrees"}
ALLOWED_TEMPERATURE_SCALES = {"celsius", "fahrenheit", "kelvin"}
ALLOWED_MOON_PHASE_SCALES = {"percent", "degrees", "phase"}
ALLOWED_OBJECT_TYPES = {"star", "planet", "nebula", "cluster", "galaxy", "comet", "shooting_star", "other"}

VALIDATED_SETTINGS = {
    "theme": "dark",
    "language": "ru",
    "units": "arcmin",
    "temperature_scale": "celsius",
    "seeing_scale": "arcsec",
    "transparency_scale": "percent",
    "moon_phase_scale": "percent",
    "wind_speed_scale": "kmh",
    "altitude_scale": "degrees",
    "show_grid": True,
    "show_coords": True,
    "auto_save": True,
    "save_interval_minutes": 60,
    "default_magnification": 100,
    "default_focus": "infinity",
    "max_objects_per_page": 50,
    "notifications_enabled": False,
    "sound_enabled": True,
    "backup_on_exit": True,
    "seeing_threshold_good": 2.0,
    "seeing_threshold_poor": 5.0,
    "transparency_threshold_good": 70,
    "transparency_threshold_poor": 30,
}
