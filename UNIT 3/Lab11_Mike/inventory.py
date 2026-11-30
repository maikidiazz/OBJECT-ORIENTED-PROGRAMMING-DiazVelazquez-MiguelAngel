"""Inventory collection and product lookup operations."""

from exceptions import ProductoNoEncontrado
from products import Producto


class Inventario:
    """Stores products and coordinates withdrawals by product code."""

    def __init__(self):
        # Three products are included; at least two are additional products.
        self.productos = {
            "P001": Producto("P001", "Keyboard", 10),
            "P002": Producto("P002", "Mouse", 15),
            "P003": Producto("P003", "Monitor", 5),
        }

    def retirar(self, product_code, quantity):
        """Find a product and delegate the withdrawal to its Producto object."""
        if product_code not in self.productos:
            raise ProductoNoEncontrado(
                f"Product code '{product_code}' was not found in the inventory."
            )

        # Do not catch product exceptions here: they propagate to main.py.
        return self.productos[product_code].retirar(quantity)
