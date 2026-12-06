import unittest

from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):
    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))

    def test_empty_list(self):
        values = []
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, [])

    def test_single_element(self):
        values = [7]
        shuffle(values, seed=1)
        self.assertEqual(values, [7])

    def test_equal_values(self):
        values = [3, 3, 3, 3]
        shuffle(values, seed=1)
        self.assertEqual(values, [3, 3, 3, 3])

    def test_duplicates_keep_counts(self):
        original = [1, 1, 2, 2, 2, -3]
        for seed in (None, 0, 1, 2, 3):
            with self.subTest(seed=seed):
                values = original[:]
                shuffle(values, seed=seed)
                self.assertEqual(len(values), len(original))
                self.assertEqual(sorted(values), sorted(original))

    def test_same_seed_same_result(self):
        original = list(range(-10, 11))
        a, b = original[:], original[:]
        shuffle(a, seed=5)
        shuffle(b, seed=5)
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()