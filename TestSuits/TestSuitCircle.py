import unittest
from geometric_lib/circle.py import area, perimeter

class TestCircle(unittest.TestCase):

# TestCases for area
    def test_area_positive_int_radius(self):
        result = area(4)
        self.assertAlmostEqual(result, 50.24)
    
    def test_area_positive_float_radius(self):
        result = area(5.0)
        self.assertAlmostEqual(result, 78.5) 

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
        result = area(4)
        self.assertAlmostEqual(result, 25.12)
    
    def test_perimeter_positive_float_radius(self):
        result = area(5.0)
        self.assertAlmostEqual(result, 31.4) 

    def test_perimeter_zero_radius(self):
        result = area(0)
        self.assertEqual(result, 0)
    
    def test_perimeter_negative_int_radius(self):
        with self.assertRaises(ValueError):
            area(-4)
    
    def test_perimeter_negative_float_radius(self):
        with self.assertRaises(ValueError):
            area(-4.5)
    
    def test_area_str(self):
        with self.assertRaises(TypeError):
            area('1')


if name == '__main__':
    unittest.main()