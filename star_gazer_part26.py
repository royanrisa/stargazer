# === Stage 26: Цветной вывод ===
# Project: StarGazer
import os

ANSI_RESET = "\033[0m"
ANSI_BOLD = "\033[1m"
ANSI_DIM = "\033[2m"
ANSI_RED = "\033[31m"
ANSI_GREEN = "\033[32m"
ANSI_YELLOW = "\033[33m"
ANSI_BLUE = "\033[34m"
ANSI_MAGENTA = "\033[35m"
ANSI_CYAN = "\033[36m"
ANSI_WHITE = "\033[37m"


def colors_enabled():
    return os.environ.get("NO_COLOR") is None


def colorize(text, color):
    if colors_enabled():
        return f"{color}{text}{ANSI_RESET}"
    return text


def print_header(title):
    print(colorize(title, ANSI_BOLD + ANSI_CYAN))
    print(colorize("-" * len(title), ANSI_DIM))


def print_object(name, type_name, magnitude, constellation):
    print(colorize(name, ANSI_BOLD + ANSI_WHITE))
    print(colorize(f"Тип: {type_name}", ANSI_GREEN))
    print(colorize(f"Созвездие: {constellation}", ANSI_BLUE))
    print(colorize(f"Звёздная величина: {magnitude}", ANSI_YELLOW))
    print()


def print_observation(date, object_name, conditions, equipment):
    print(colorize(date, ANSI_WHITE))
    print(colorize(f"Наблюдали объект {object_name}", ANSI_GREEN))
    print(colorize(f"Условия: {conditions}", ANSI_DIM))
    print(colorize(f"Оборудование: {equipment}", ANSI_MAGENTA))
    print()
