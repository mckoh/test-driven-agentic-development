import sys

from unittest import TestCase, TestLoader, TextTestRunner
from pathlib import Path

# Pfad zum src-Verzeichnis hinzufügen, damit imports funktionieren
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from main import shippment_costs, discount, total

class TestHeavy(TestCase):

    def setUp(self):
        self.weight = 1.5

    def test_heavy_cheap(self):
        total = 50
        cost = shippment_costs(total, self.weight)
        self.assertEqual(cost, total + 10)

    def test_heavy_expensive(self):
        total = 150
        cost = shippment_costs(total, self.weight)
        self.assertEqual(cost, total)

    def test_heavy_100(self):
        cost = shippment_costs(100, self.weight)
        self.assertEqual(cost, 100)


class TestLight(TestCase):

    def setUp(self):
        self.weight = 0.5

    def test_ligth_cheap(self):
        total = 50
        cost = shippment_costs(total, self.weight)
        self.assertEqual(cost, total + 5)

    def test_ligth_100(self):
        total = 100
        cost = shippment_costs(total, self.weight)
        self.assertEqual(total, 100)

    def test_ligth_expensive(self):
        total = 150
        cost = shippment_costs(total, self.weight)
        self.assertEqual(cost, total)

class TestOne(TestCase):

    def setUp(self):
        self.weight = 1

    def test_1_cheap(self):
        total = 50
        cost = shippment_costs(total, self.weight)
        self.assertEqual(cost, total + 5)

    def test_1_expensive(self):
        total = 150
        cost = shippment_costs(total, self.weight)
        self.assertEqual(cost, total)

    def test_1_100(self):
        total = 100
        cost = shippment_costs(total, self.weight)
        self.assertEqual(cost, total)

class TestDiscount(TestCase):

    def test_discount_standard_above_200(self):
        """Test standard customer discount above 200 EUR"""
        total = 200
        discount_amount = discount(total, "standard")
        self.assertEqual(discount_amount, total * 0.03)

    def test_discount_standard_below_200(self):
        """Test standard customer discount below 200 EUR"""
        total = 150
        discount_amount = discount(total, "standard")
        self.assertEqual(discount_amount, 0)

    def test_discount_premium_below_150(self):
        """Test premium customer discount below 150 EUR"""
        total = 100
        discount_amount = discount(total, "premium")
        self.assertEqual(discount_amount, total * 0.05)

    def test_discount_premium_above_150(self):
        """Test premium customer discount above 150 EUR"""
        total = 150
        discount_amount = discount(total, "premium")
        self.assertEqual(discount_amount, total * 0.10)

    def test_discount_premium_above_200(self):
        """Test premium customer discount above 200 EUR"""
        total = 200
        discount_amount = discount(total, "premium")
        self.assertEqual(discount_amount, total * 0.10)

class TestTotal(TestCase):

    def test_total_standard_customer_cheap_light(self):
        """Test total calculation for standard customer with cheap item and light weight"""
        total_amount = 50
        weight = 0.5
        customer_group = "standard"
        result = total(total_amount, weight, customer_group)
        # Kein Rabatt (unter 200), 5 EUR Versandkosten
        expected = 50 + 5
        self.assertEqual(result, expected)

    def test_total_standard_customer_expensive_light(self):
        """Test total calculation for standard customer with expensive item and light weight"""
        total_amount = 250
        weight = 0.5
        customer_group = "standard"
        result = total(total_amount, weight, customer_group)
        # 3% Rabatt (250 * 0.03 = 7.5), kein Versand (ab 100)
        expected = 250 - 7.5
        self.assertEqual(result, expected)

    def test_total_premium_customer_cheap_heavy(self):
        """Test total calculation for premium customer with cheap item and heavy weight"""
        total_amount = 80
        weight = 2
        customer_group = "premium"
        result = total(total_amount, weight, customer_group)
        # 5% Rabatt (80 * 0.05 = 4), 10 EUR Versandkosten
        expected = (80 - 4) + 10
        self.assertEqual(result, expected)

    def test_total_premium_customer_expensive_heavy(self):
        """Test total calculation for premium customer with expensive item and heavy weight"""
        total_amount = 200
        weight = 2
        customer_group = "premium"
        result = total(total_amount, weight, customer_group)
        # 10% Rabatt (200 * 0.10 = 20), kein Versand (ab 100)
        expected = 200 - 20
        self.assertEqual(result, expected)

    def test_total_premium_customer_boundary_150(self):
        """Test total calculation for premium customer at 150 EUR boundary"""
        total_amount = 150
        weight = 1.5
        customer_group = "premium"
        result = total(total_amount, weight, customer_group)
        # 10% Rabatt (150 * 0.10 = 15), 0 EUR Versandkosten
        expected = (150 - 15) + 0
        self.assertEqual(result, expected)

    def test_total_standard_customer_boundary_200(self):
        """Test total calculation for standard customer at 200 EUR boundary"""
        total_amount = 200
        weight = 1
        customer_group = "standard"
        result = total(total_amount, weight, customer_group)
        # 3% Rabatt (200 * 0.03 = 6), kein Versand (ab 100)
        expected = 200 - 6
        self.assertEqual(result, expected)

if __name__ == "__main__":
    loader = TestLoader()
    test_classes = [TestHeavy, TestLight, TestOne, TestDiscount, TestTotal]
    for case in test_classes:
        suite = loader.loadTestsFromTestCase(case)
        runner = TextTestRunner(verbosity=1)
        runner.run(suite)