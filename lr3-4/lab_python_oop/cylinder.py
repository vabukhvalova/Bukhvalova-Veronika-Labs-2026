import math
from .figure import Figure

class Cylinder(Figure):
    """Класс «Цилиндр» — наследник Figure."""

    def __init__(self, radius, height):
        super().__init__("Цилиндр")
        self.radius = radius
        self.height = height

    @property
    def radius(self):
        """Радиус основания цилиндра."""
        return self.__radius

    @radius.setter
    def radius(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Радиус должен быть числом")
        if value <= 0:
            raise ValueError("Радиус цилиндра должен быть положительным")
        self.__radius = value

    @property
    def height(self):
        """Высота цилиндра."""
        return self.__height

    @height.setter
    def height(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Высота должна быть числом")
        if value <= 0:
            raise ValueError("Высота цилиндра должна быть положительной")
        self.__height = value

    def volume(self):
        """Объём цилиндра: π·r²·h."""
        return math.pi * (self.__radius ** 2) * self.__height

    def surface_area(self):
        """Площадь полной поверхности: 2·π·r·(r + h)."""
        return 2 * math.pi * self.__radius * (self.__radius + self.__height)

    def get_full_info(self):
        """ПЕРЕОПРЕДЕЛЯЕМ метод родителя, добавляем радиус и высоту."""
        base_info = super().get_full_info()
        return (
            base_info
            + f"\nРадиус: {self.__radius:.2f}"
            + f"\nВысота: {self.__height:.2f}"
        )