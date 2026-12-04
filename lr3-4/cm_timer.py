import time
from contextlib import contextmanager


class cm_timer_1:
    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.time() - self.start
        print(f"time: {elapsed:.1f}")


@contextmanager
def cm_timer_2():
    start = time.time()
    try:
        yield
    finally:
        elapsed = time.time() - start
        print(f"time: {elapsed:.1f}")


if __name__ == "__main__":
    try:
        sleep_time = float(
            input("Введите время задержки в секундах (например, 1.5): ")
        )
    except ValueError:
        sleep_time = 1.5
        print(f"Некорректный ввод. Используем {sleep_time} сек.")

    print("\nТест cm_timer_1:")
    with cm_timer_1():
        time.sleep(sleep_time)

    print("\nТест cm_timer_2:")
    with cm_timer_2():
        time.sleep(sleep_time)