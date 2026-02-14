import unittest

class TechStoreInventory:
    def __init__(self, product_name, stock):
        self.product_name = product_name
        self.stock = stock

    def process_sale(self, quantity):
        if quantity > self.stock:
            return "Out of Stock"
        self.stock -= quantity
        return "Sale Successful"

class TestInventory(unittest.TestCase):
    def setUp(self):
        # Escenario: MacBook Air con 10 unidades en stock
        self.item = TechStoreInventory("MacBook Air", 10)

    def test_successful_sale(self):
        """Relación con INV_001: Verifica descuento de stock."""
        result = self.item.process_sale(3)
        self.assertEqual(result, "Sale Successful")
        self.assertEqual(self.item.stock, 7)

    def test_insufficient_stock(self):
        """Relación con INV_002: Verifica bloqueo por falta de stock."""
        result = self.item.process_sale(15)
        self.assertEqual(result, "Out of Stock")
        self.assertEqual(self.item.stock, 10)
