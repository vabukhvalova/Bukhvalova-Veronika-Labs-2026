import random


def gen_random(num_count, begin, end):
    """Генератор только чётные числа из диапазона [начало, конец]."""
    if num_count < 0:
        raise ValueError("Количество чисел не может быть отрицательным")

    if begin > end:
        begin, end = end, begin

    evens = [x for x in range(begin, end + 1) if x % 2 == 0]

    if not evens:
        raise ValueError("В заданном диапазоне нет чётных чисел")

    for _ in range(num_count):
        yield random.choice(evens)


if __name__ == "__main__":
    try:
        num_count = int(input("Сколько случайных чисел сгенерировать? "))
        begin = int(input("Начало диапазона: "))
        end = int(input("Конец диапазона: "))

        print(
            f"\nГенерация {num_count} чётных чисел "
            f"в диапазоне от {begin} до {end}:"
        )

        for num in gen_random(num_count, begin, end):
            print(num)

    except ValueError as exc:
        print(f"Ошибка: {exc}. Вводите целые числа.")