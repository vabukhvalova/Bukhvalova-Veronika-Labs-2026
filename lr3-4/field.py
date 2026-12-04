def field(items, *args):
    assert len(args) > 0

    if len(args) == 1:
        key = args[0]
        for item in items:
            value = item.get(key)
            if value is not None:
                yield value
    else:
        for item in items:
            result = {
                key: item[key]
                for key in args
                if item.get(key) is not None
            }
            if result:
                yield result


def parse_number(prompt):
    """Ввод числа из терминала. Пусто/None/нет — пропустить поле."""
    raw = input(prompt).strip().replace(",", ".")
    if raw == "" or raw.lower() in ("none", "нет", "-"):
        return None
    try:
        return int(raw) if raw.lstrip("-").isdigit() else float(raw)
    except ValueError:
        print("Некорректное число, поле будет пропущено.")
        return None


if __name__ == "__main__":
    print("Введите данные куба, цилиндра, тетраэдра. Для завершения оставьте название пустым.\n")

    figures = []

    while True:
        name = input("Название фигуры: ").strip()
        if not name:
            break

        volume = parse_number("Объём (Enter/None — пропустить): ")
        surface_area = parse_number("Площадь поверхности (Enter/None — пропустить): ")

        item = {"name": name}
        if volume is not None:
            item["volume"] = volume
        if surface_area is not None:
            item["surface_area"] = surface_area

        figures.append(item)

    if not figures:
        print("\nСписок пуст — используем тестовые данные.")
        figures = [
            {"name": "Куб", "volume": 27, "surface_area": 54},
            {"name": "Цилиндр", "volume": 100, "surface_area": 120},
            {"name": "Тетраэдр", "volume": 15, "surface_area": 40},
            {"name": "Куб без объёма", "volume": None, "surface_area": 96},
        ]

    print("\nДоступные ключи: name, volume, surface_area")
    keys_input = input(
        "Введите ключи через запятую (например, name,volume): "
    ).strip()

    if keys_input:
        keys = [k.strip() for k in keys_input.split(",") if k.strip()]
    else:
        keys = ["name"]

    print("\nРезультат:")
    for value in field(figures, *keys):
        print(value)