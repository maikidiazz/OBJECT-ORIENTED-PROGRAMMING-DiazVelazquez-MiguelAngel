"""Custom exceptions for inventory operations."""


class ErrorInventario(Exception):
    """Base exception for inventory-related errors."""


class ProductoNoEncontrado(ErrorInventario):
    """Raised when a product code is not present in the inventory."""


class CantidadInvalida(ErrorInventario):
    """Raised when a withdrawal quantity is not a positive integer."""


class StockInsuficiente(ErrorInventario):
    """Raised when the requested quantity exceeds the available stock."""
