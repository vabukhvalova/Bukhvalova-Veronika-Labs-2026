import json
import random
import os

from print_result import print_result
from cm_timer import cm_timer_1

path = os.path.join(os.path.dirname(__file__), 'data_light.json')

with open(path, encoding='utf-8') as f:
    data = json.load(f)


@print_result
def f1(arg):
    """
    f1: Извлекает названия вакансий (job-name), убирает дубликаты, 
    сортирует по убыванию длины, затем по алфавиту.
    """
    return sorted(
        set(item["job-name"] for item in arg if item.get("job-name")),
        key=lambda x: (-len(x), x.lower())
    )


@print_result
def f2(arg):
    """
    f2: Фильтр. Оставляем 
    инженеров, врачей, менеджеров и специалистов.
    """
    return list(filter(
        lambda x: x.lower().startswith(("инженер")), 
        arg
    ))


@print_result
def f3(arg):
    """
    f3: Ко всем отфильтрованным названиям добавляет приписку.
    """
    return list(map(lambda x: x + " с опытом Python", arg))


@print_result
def f4(arg):
    """
    f4: Генерирует случайные зарплаты, форматирует строки 
    и добавляет в конец среднюю зарплату.
    """
    random.seed(42)
    salaries = [random.randint(100000, 200000) for _ in arg]
    
    result = [f"{t} - {s:,} руб.".replace(',', ' ') for t, s in zip(arg, salaries)]
    
    if salaries:
        avg = sum(salaries) // len(salaries)
        result.append(f"Средняя зарплата: {avg:,} руб.".replace(',', ' '))
        
    return result


if __name__ == '__main__':
    with cm_timer_1():
        f4(f3(f2(f1(data))))