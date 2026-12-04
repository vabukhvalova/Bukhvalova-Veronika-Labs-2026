from .figure import Figure


class Cube(Figure):

    def __init__(self, side):
        super().__init__("Куб")
        self.side = side

    @property
    def side(self):
        """Длина ребра куба."""
        return self.__side

    @side.setter
    def side(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Длина ребра должна быть числом")
        if value <= 0:
            raise ValueError("Длина ребра куба должна быть положительной")
        self.__side = value

    def volume(self):
        return self.__side ** 3

    def surface_area(self):
        return 6 * (self.__side ** 2)