import subprocess
import sys
import unittest
from pathlib import Path


CLI = Path(__file__).with_name("pricing_cli.py")


class PricingCliTest(unittest.TestCase):
    def test_prints_total_including_tax(self):
        result = subprocess.run(
            [sys.executable, "-B", CLI, "2.50", "4"],
            capture_output=True, text=True, check=True,
        )
        self.assertEqual(result.stdout, "10.60\n")

    def test_rejects_fractional_quantity(self):
        result = subprocess.run(
            [sys.executable, "-B", CLI, "2.50", "1.5"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("quantity", result.stderr)


if __name__ == "__main__":
    unittest.main()
