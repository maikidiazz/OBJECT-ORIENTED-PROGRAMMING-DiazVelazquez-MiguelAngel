"""Main program for the inventory withdrawal application."""

from inventory import Inventario
from exceptions import ErrorInventario


def main():
    """Read user input, perform one withdrawal, and report its result."""
    inventory = Inventario()

    print("=== Inventory Withdrawal ===")
    product_code = input("Enter product code (P001, P002, P003): ").strip()

    try:
        # int() converts the entered text; non-numeric text raises ValueError.
        quantity = int(input("Enter quantity to withdraw: "))
        remaining_stock = inventory.retirar(product_code, quantity)

    # ValueError handles text that cannot be converted to an integer.
    except ValueError:
        print("ValueError: Please enter a whole number for the quantity.")

    # ErrorInventario catches all custom inventory exceptions through inheritance.
    except ErrorInventario as error:
        print(f"{type(error).__name__}: {error}")

    else:
        # else runs only when the withdrawal completed without an exception.
        print("Withdrawal successful.")
        print(f"Product: {inventory.productos[product_code].name}")
        print(f"Remaining stock: {remaining_stock}")


if __name__ == "__main__":
    main()
