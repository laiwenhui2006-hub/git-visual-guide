import unittest

from pricing import subtotal, total


class PricingTest(unittest.TestCase):
    def test_total_with_discount(self):
        self.assertAlmostEqual(total([(10, 1)], discount=5), 5.3)

    def test_subtotal(self):
        self.assertEqual(subtotal([(10, 2), (5, 1)]), 25)

    def test_total(self):
        self.assertAlmostEqual(total([(10, 1)]), 10.6)


if __name__ == "__main__":
    unittest.main()
