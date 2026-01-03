import unittest
from discount import discount

class DiscountTest(unittest.TestCase):
    def test_discount(self):
        self.assertEqual(discount(100, 0.2), 80)
