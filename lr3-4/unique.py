class Unique:
    """Итератор не более N уникальных элементов."""

    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.limit = kwargs.get("limit")
        self.ignore_case = kwargs.get("ignore_case", False)
        self.seen = set()
        self.count = 0

    def __next__(self):
        while True:
            if self.limit is not None and self.count >= self.limit:
                raise StopIteration

            item = next(self.items)

            key = item
            if self.ignore_case and isinstance(item, str):
                key = item.lower()

            if key not in self.seen:
                self.seen.add(key)
                self.count += 1
                return item

    def __iter__(self):
        return self


if __name__ == "__main__":
    data_input = input(
        "Введите элементы через пробел (например, a A b B c): "
    ).split()

    limit_input = input(
        "Максимум уникальных элементов "
        "(Enter — без ограничения): "
    ).strip()

    try:
        limit = int(limit_input) if limit_input else None
    except ValueError:
        print("Некорректный лимит, будут выведены все уникальные элементы.")
        limit = None

    ignore_input = input(
        "Игнорировать регистр строк? (y/n, Enter = нет): "
    ).strip().lower()

    ignore_case = ignore_input in ("y", "yes", "д", "да", "1")

    print("\nРезультат:")
    for item in Unique(data_input, limit=limit, ignore_case=ignore_case):
        print(item)