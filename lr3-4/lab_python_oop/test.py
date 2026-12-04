import unittest
from lab_python_oop.cube import Cube
from lab_python_oop.cylinder import Cylinder
from lab_python_oop.tetrahedron import Tetrahedron

class TestFigures(unittest.TestCase):
    """Класс с тестами для наших геометрических фигур."""

    def test_cube_volume(self):
        """Проверка объема куба с ребром 5 (5^3 = 125)."""
        cube = Cube(5)
        self.assertEqual(cube.volume(), 125)

    def test_cube_surface_area(self):
        """Проверка площади куба с ребром 5 (6 * 5^2 = 150)."""
        cube = Cube(5)
        self.assertEqual(cube.surface_area(), 150)

    def test_cylinder_volume(self):
        """Проверка объема цилиндра (r=3, h=4). Формула: π*r^2*h = 36π."""
        cyl = Cylinder(3, 4)
        self.assertAlmostEqual(cyl.volume(), 113.097, places=3)

    def test_tetrahedron_surface_area(self):
        """Проверка площади тетраэдра с ребром 6."""
        tetra = Tetrahedron(6)
        self.assertAlmostEqual(tetra.surface_area(), 62.354, places=3)

    def test_negative_side_raises_error(self):
        """Проверка, что при отрицательном ребре вызывается ValueError."""
        with self.assertRaises(ValueError):
            Cube(-5)

    def test_string_input_raises_error(self):
        """Проверка, что при вводе строки вместо числа вызывается ValueError."""
        with self.assertRaises(ValueError):
            Tetrahedron("это не число")

if __name__ == '__main__':
    unittest.main()