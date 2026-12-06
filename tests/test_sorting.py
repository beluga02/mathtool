import unittest

from calc.sorting import METHODS


class SortingTests(unittest.TestCase):
    CASES = [[5], [2, 1], [3, 1, 2], [4, 4, 1, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1],
             [2, 2, 2], [-3, 0, 3, -3, 100, -100], [5, 3, 5, -2, 3]]

    def test_all_methods_both_directions(self):
        for name, method in METHODS.items():
            for original in self.CASES:
                for descending in (False, True):
                    with self.subTest(method=name, original=original, descending=descending):
                        values = original[:]
                        result = method(values, descending)
                        self.assertIsNone(result)
                        self.assertEqual(values, sorted(original, reverse=descending))

    def test_default_direction_is_ascending(self):
        for name, method in METHODS.items():
            with self.subTest(method=name):
                values = [3, 1, 2]
                method(values)
                self.assertEqual(values, [1, 2, 3])

    def test_seven_methods(self):
        self.assertCountEqual(METHODS, ["bubble", "selection", "insertion", "counting",
                                        "quick", "merge", "heap"])


if __name__ == "__main__":
    unittest.main()