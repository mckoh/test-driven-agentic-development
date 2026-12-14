import sys

from unittest import TestCase, TestLoader, TextTestRunner
from pathlib import Path

# Pfad zum src-Verzeichnis hinzufügen, damit imports funktionieren
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from main import shippment_costs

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

if __nama__ == "__main__":
    loader = TestLoader()
    test_classes = [TestHeavy, TestLight, TestOne]
    for case in test_classes:
        suite = loader.loadTestsFromTestCase(case)
        runner = TextTestRunner(verbosity=1)
        runner.run(suite)