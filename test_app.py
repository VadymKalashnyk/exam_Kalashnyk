import unittest
from app import app, calculate_tax


class TestTaxCalculatorAPI(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_tax_by_categories(self):
        self.assertEqual(calculate_tax(1000, "food"), 70.0)
        self.assertEqual(calculate_tax(1000, "standard"), 200.0)
        self.assertEqual(calculate_tax(1000, "luxury"), 300.0)

    def test_zero_amount(self):
        self.assertEqual(calculate_tax(0, "standard"), 0.0)


    def test_invalid_category_raises_exception(self):
        with self.assertRaises(ValueError):
            calculate_tax(500, "unknown")


    def test_api_negative_amount_returns_400(self):
        response = self.client.get("/tax?amount=-5&category=food")
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()