if __name__ == "__main__":
    data_input = input(
        "Введите числа через пробел (например, 4 -30 30 100 -100): "
    )

    try:
        data = list(map(int, data_input.split()))
    except ValueError:
        print("Ошибка: нужно вводить только целые числа.")
        data = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]
        print("Использованы данные по умолчанию:", data)

    result = sorted(data, key=abs, reverse=True)
    print("\nБез lambda:", result)

    result_with_lambda = sorted(data, key=lambda x: abs(x), reverse=True)
    print("С lambda:  ", result_with_lambda)