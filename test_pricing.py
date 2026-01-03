import unittest

from pricing import subtotal, total


class PricingTest(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(subtotal([(10, 2), (5, 1)]), 25)

    def test_total(self):
        self.assertEqual(total([(10, 1)]), 10.6)


if __name__ == "__main__":
    unittest.main()

class EpisodeEightFailure(unittest.TestCase):
    def test_demonstration(self):
        self.assertEqual(1, 2)
