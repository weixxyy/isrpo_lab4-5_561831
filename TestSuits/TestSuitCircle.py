import math
import unittest
from geometric_lib.circle import area, perimeter

class TestCircle(unittest.TestCase):

# TestCases for area
    def test_area_positive_int_radius(self):
        result = area(4)
        self.assertAlmostEqual(result, 16 * math.pi)

    def test_area_positive_float_radius(self):
        result = area(5.0)
        self.assertAlmostEqual(result, 25 * math.pi)

    def test_area_zero_radius(self):
        result = area(0)
        self.assertEqual(result, 0)

    def test_area_negative_int_radius(self):
        with self.assertRaises(ValueError):
            area(-4)

    def test_area_negative_float_radius(self):
        with self.assertRaises(ValueError):
            area(-4.5)

    def test_area_str(self):
        with self.assertRaises(TypeError):
            area('1')

# TestCases for perimeter
    def test_perimeter_positive_int_radius(self):
        result = perimeter(4)
        self.assertAlmostEqual(result, 8 * math.pi)

    def test_perimeter_positive_float_radius(self):
        result = perimeter(5.0)
        self.assertAlmostEqual(result, 10 * math.pi)

    def test_perimeter_zero_radius(self):
        result = perimeter(0)
        self.assertEqual(result, 0)

    def test_perimeter_negative_int_radius(self):
        with self.assertRaises(ValueError):
            perimeter(-4)

    def test_perimeter_negative_float_radius(self):
        with self.assertRaises(ValueError):
            perimeter(-4.5)

    def test_perimeter_str(self):
        with self.assertRaises(TypeError):
            perimeter('1')


if __name__ == "__main__":
    unittest.main()
