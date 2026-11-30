"""Product model and product-level stock operations."""

from exceptions import CantidadInvalida, StockInsuficiente


class Producto:
    """Represents one product and its available stock."""

    def __init__(self, code, name, stock):
        self.code = code
        self.name = name
        self.stock = stock

    def retirar(self, quantity):
        """Withdraw a positive integer quantity and return the remaining stock."""
        # Validate the type and value before changing the stock.
        # bool is rejected explicitly because bool is a subclass of int in Python.
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            # raise stops the operation and sends the custom exception to the caller.
            raise CantidadInvalida(
                "The quantity must be a positive integer greater than zero."
            )

        # Check availability before deducting anything from the product.
        if quantity > self.stock:
            raise StockInsuficiente(
                f"Not enough stock for {self.name}. Available stock: {self.stock}."
            )

        self.stock -= quantity
        return self.stock
