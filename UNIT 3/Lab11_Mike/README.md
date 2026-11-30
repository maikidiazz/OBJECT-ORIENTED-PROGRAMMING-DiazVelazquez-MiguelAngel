# Lab 11 – Exception Handling in OOP

## Project structure

```text
Lab11_Inventory/
├── main.py
├── products.py
├── inventory.py
├── exceptions.py
├── README.md
└── evidence/
    ├── 01_success.png
    ├── 02_product_not_found.png
    └── 03_insufficient_stock.png
```

## Requirements

- Python 3.8 or later
- No external packages are required to run the program.

## How to run

1. Open the `Lab11_Inventory` folder in Visual Studio Code.
2. Open the integrated terminal in that folder.
3. Run:

   ```bash
   python main.py
   ```

4. Enter a product code and a quantity when prompted.

Available products:

| Code | Product | Initial stock |
|---|---|---:|
| P001 | Keyboard | 10 |
| P002 | Mouse | 15 |
| P003 | Monitor | 5 |

## Required test scenarios

Run `python main.py` separately for each test:

| Test | Product code | Quantity | Expected result |
|---|---|---:|---|
| 1. Successful withdrawal | P001 | 3 | Success; remaining stock is 7 |
| 2. Product not found | P999 | 2 | `ProductoNoEncontrado` |
| 3. Zero quantity | P001 | 0 | `CantidadInvalida` |
| 4. Negative quantity | P001 | -2 | `CantidadInvalida` |
| 5. Quantity greater than stock | P003 | 6 | `StockInsuficiente` |
| 6. Text instead of a number | P001 | abc | `ValueError` |

Each run starts with a fresh inventory, so the initial stock is restored when the program is run again.

## Design and exception handling

- `products.py`: `Producto` validates a withdrawal and changes its own stock only after all checks pass.
- `inventory.py`: `Inventario` checks whether a product code exists and delegates the withdrawal to that product.
- `exceptions.py`: defines `ErrorInventario` as the base exception and the three specific inventory exceptions as subclasses.
- `main.py`: handles `ValueError` and `ErrorInventario`. Its `else` block reports success only when no exception occurred.

The separation of these responsibilities applies the Single Responsibility Principle (SRP). Product exceptions are not swallowed by `Inventario`; they propagate to `main.py`.

## Evidence

The PNG files in `evidence/` show output captured from actual executions of `main.py` for a successful withdrawal and two handled errors. They are output captures, not photographs of a physical screen.
