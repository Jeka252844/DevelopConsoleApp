import unittest
from solve.equations import solve_quadratic

class EquationsTest(unittest.TestCase):
    def test_quadratic(self):
        res = solve_quadratic({"a":1, "b":2, "c":-3})[2]
        self.assertEqual(res, 'x1 = 1.000, x2 = -3.000')