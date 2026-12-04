from tabulate import tabulate

from lab_python_oop.cube import Cube
from lab_python_oop.cylinder import Cylinder
from lab_python_oop.tetrahedron import Tetrahedron


def demonstrate_all():
    """Запрашивает данные для всех трех фигур и строит сводную таблицу."""
    print("\n--- Ввод данных для сводной таблицы ---")
    try:
        side = float(input("Введите длину ребра куба: "))
        radius = float(input("Введите радиус цилиндра: "))
        height = float(input("Введите высоту цилиндра: "))
        edge = float(input("Введите длину ребра тетраэдра: "))
        
        figures = [
            Cube(side),         
            Cylinder(radius, height),       
            Tetrahedron(edge),    
        ]
    except ValueError as error:
        print(f"\nОшибка при создании фигур: {error}")
        print("Возврат в главное меню...")
        return

    data = []
    for fig in figures:
        data.append([
            fig.name,
            f"{fig.volume():.2f}",
            f"{fig.surface_area():.2f}",
        ])

    table = tabulate(
        data,
        headers=["Фигура", "Объём", "Площадь поверхности"],
        tablefmt="grid",
    )

    print("\n=== Сводная таблица созданных объектов ===")
    print(table)


def show_menu():
    """Меню выбора."""
    print("\n=== Выберите фигуру для демонстрации ===")
    print("1 — Куб")
    print("2 — Цилиндр")
    print("3 — Тетраэдр")
    print("4 — Показать все объекты (таблица)")
    print("0 — Выход")


def main():
    """Точка входа в программу."""
    demonstrate_all()  

    while True:
        show_menu()
        choice = input("Ваш выбор: ").strip()

        if choice == "0":
            print("До свидания!")
            break

        elif choice == "1":
            try:
                side = float(input("Введите длину ребра куба: "))
                cube = Cube(side)
                print()
                print(cube) 
            except ValueError as error:
                print(f"Ошибка: {error}")

        elif choice == "2":
            try:
                radius = float(input("Введите радиус цилиндра: "))
                height = float(input("Введите высоту цилиндра: "))
                cyl = Cylinder(radius, height)
                print()
                print(cyl)
            except ValueError as error:
                print(f"Ошибка: {error}")

        elif choice == "3":
            try:
                edge = float(input("Введите длину ребра тетраэдра: "))
                tetra = Tetrahedron(edge)
                print()
                print(tetra)
            except ValueError as error:
                print(f"Ошибка: {error}")

        elif choice == "4":
            demonstrate_all()

        else:
            print("Неверный ввод. Попробуйте снова.")


if __name__ == "__main__":
    main()