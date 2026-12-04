from abc import ABC, abstractmethod

class Figure(ABC):

    def __init__(self, name):
        self.__name = name

    @property
    def name(self):
        return self.__name

    @abstractmethod
    def volume(self):
        """Вычислить объём фигуры."""
        pass

    @abstractmethod
    def surface_area(self):
        pass

    def get_full_info(self):
        return (
            f"Фигура: {self.name}\n"
            f"Объём: {self.volume():.2f}\n"
            f"Площадь поверхности: {self.surface_area():.2f}"
        )

    def __str__(self):
        return self.get_full_info()