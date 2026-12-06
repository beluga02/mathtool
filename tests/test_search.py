import unittest

from calc.arrays import binary_search


class SearchTests(unittest.TestCase):
    def test_found(self):
        values = [-76, -5, 24, 43, 81]
        index = binary_search(values, 43)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 43)

    def test_first_element_index_zero(self):
        values = [1, 2, 3]
        index = binary_search(values, 1)
        self.assertIsNotNone(index)
        self.assertEqual(index, 0)

    def test_missing(self):
        self.assertIsNone(binary_search([1, 3, 5], 4))

    def test_duplicates_any_index(self):
        values = [1, 3, 3, 3, 5]
        index = binary_search(values, 3)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 3)

    def test_empty_list(self):
        self.assertIsNone(binary_search([], 1))


if __name__ == "__main__":
    unittest.main()