import unittest

from pricing import subtotal


class PricingTest(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(subtotal([(10, 2), (5, 1)]), 25)


if __name__ == "__main__":
    unittest.main()
