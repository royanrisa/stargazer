# === Stage 13: Недельный отчёт ===
# Project: StarGazer
def generate_weekly_report(observations, equipment_name=""):
    """Формирует недельный отчёт по наблюдениям в виде текстовой таблицы."""
    header = (
        f"{'Дата':<12} {'Время':<10} {'Объект':<20} "
        f"{'Тип':<10} {'Вел.':<6} {'Созвездие':<15} {'Условия':<10} {'Оборудование'}"
    )
    print(header)
    print("-" * len(header))

    if not observations:
        print("Записи за неделю отсутствуют.")
        return

    total_objects = 0
    total_sessions = 0

    for obs in observations:
        date = obs.get("date", "—")
        time = obs.get("time", "—")
        name = obs.get("name", "—")
        obj_type = obs.get("type", "—")
        magnitude = obs.get("magnitude", "—")
        constellation = obs.get("constellation", "—")
        conditions = obs.get("conditions", "—")
        total_objects += 1
        total_sessions += 1
        print(
            f"{date:<12} {time:<10} {name:<20} {obj_type:<10} "
            f"{magnitude:<6} {constellation:<15} {conditions:<10} {equipment_name}"
        )

    print("-" * len(header))
    print(f"Всего объектов: {total_objects}")
    print(f"Всего сессий: {total_sessions}")
    if total_objects:
        print(f"Уникальных объектов: {len(set(o.get('name', '') for o in observations if o.get('name')))}")
