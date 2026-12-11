import unittest

from calc.equation import solve
from calc.sorting import quick

class solveTest(unittest.TestCase):
    def test(self):
        x1 = solve(1,2,-3)[2]
        x2 = [1, -3]
        quick(x1)
        quick(x2)
        self.assertEqual(x1, x2)

        # -3 1  == -3 1 
        