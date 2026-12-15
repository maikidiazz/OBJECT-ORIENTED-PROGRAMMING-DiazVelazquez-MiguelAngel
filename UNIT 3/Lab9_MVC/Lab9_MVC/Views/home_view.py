import tkinter as tk
from tkinter import ttk, messagebox
from Models.products_model import Product
from Controller.reportes_controller import ReportesController


class HomeView:
    def __init__(self, root):
        self.root = root
        self.root.title("Lab 9 - Exportar productos")
        self.root.geometry("520x350")

        self.model = Product()
        self.reportes_controller = ReportesController(self.model, self.root)

        self.crear_interfaz()

    def crear_interfaz(self):
        formulario = ttk.Frame(self.root, padding=25)
        formulario.pack(fill="both", expand=True)

        ttk.Label(
            formulario,
            text="Exportación de productos",
            font=("Arial", 16, "bold")
        ).pack(pady=(10, 20))

        ttk.Label(
            formulario,
            text="Selecciona el formato del reporte:"
        ).pack(anchor="w", pady=(5, 8))

        self.combo_formato = ttk.Combobox(
            formulario,
            values=["CSV", "TXT", "JSON", "PDF"],
            state="readonly",
            width=22
        )
        self.combo_formato.pack(fill="x")
        self.combo_formato.current(0)

        ttk.Button(
            formulario,
            text="Exportar reporte",
            command=lambda: self.reportes_controller.generar_reporte(
                self.combo_formato.get()
            )
        ).pack(fill="x", pady=(15, 8))

        ttk.Button(
            formulario,
            text="Salir",
            command=self.root.destroy
        ).pack(fill="x")

        ttk.Label(
            formulario,
            text="El archivo se guardará en la ubicación que elijas.",
            foreground="gray"
        ).pack(pady=(18, 0))
