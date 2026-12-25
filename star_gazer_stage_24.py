# === Stage 24: Табличный вывод ===
# Project: StarGazer
from textwrap import wrap


def truncate(value, limit):
    if value is None:
        return ""
    text = str(value)
    if len(text) <= limit:
        return text
    if limit <= 1:
        return text[:limit]
    return text[:limit - 1].rstrip() + "…"


def format_row(row, widths):
    return "  ".join(truncate(cell, widths[name]) for name, cell in row.items())


def render_table(headers, rows, widths, limit=28):
    header_line = format_row(headers, widths)
    separator = "  ".join("-" * (widths[name] + 2) for name in widths)
    body_lines = [header_line, separator]
    for row in rows:
        body_lines.append(format_row(row, widths))
    wrapped = [line for block in body_lines for line in wrap(block, limit, break_long_words=False, break_on_hyphens=False)]
    return "\n".join(wrapped)


def build_columns(observations):
    names = ["название", "тип", "величина", "созвездие"]
    widths = {}
    for name in names:
        values = [header(name)]
        for obs in observations:
            values.append(obs.get(name, ""))
        widths[name] = max(len(v) for v in values)
    return names, widths


def header(name):
    return {
        "название": "Объект",
        "тип": "Тип",
        "величина": "Величина",
        "созвездие": "Созвездие",
    }.get(name, name.title())


def table_view(observations):
    if not observations:
        return "Нет наблюдений для отображения."
    names, widths = build_columns(observations)
    rows = [obs.get(name, "") for obs in observations for name in names]
    return render_table(names, rows, widths)


if __name__ == "__main__":
    data = [
        {"название": "NGC 224", "тип": "Галактика", "величина": 7.5, "созвездие": "Дева"},
        {"название": "M42", "тип": "Туманность", "величина": 6.0, "созвездие": "Орион"},
        {"название": "IC 1101", "тип": "Галактика", "величина": 13.7, "созвездие": "Дева"},
    ]
    print(table_view(data))
