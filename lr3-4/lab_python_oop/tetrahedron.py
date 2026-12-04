import math
from .figure import Figure

class Tetrahedron(Figure):
    def __init__(self, edge):
        super().__init__("Тетраэдр")
        self.edge = edge

    @property
    def edge(self):
        """Длина ребра тетраэдра."""
        return self.__edge

    @edge.setter
    def edge(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Длина ребра должна быть числом")
        if value <= 0:
            raise ValueError("Длина ребра тетраэдра должна быть положительной")
        self.__edge = value

    def volume(self):
        """Объём правильного тетраэдра: a³ / (6·√2)."""
        return (self.__edge ** 3) / (6 * math.sqrt(2))

    def surface_area(self):
        """Площадь поверхности правильного тетраэдра: √3 · a²."""
        return math.sqrt(3) * (self.__edge ** 2)