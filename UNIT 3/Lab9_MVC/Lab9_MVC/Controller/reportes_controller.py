from tkinter import filedialog, messagebox
from Models.exportadores import (
    ExportadorCSV,
    ExportadorTXT,
    ExportadorJSON,
    ExportadorPDF
)


class ReportesController:
    def __init__(self, modelo, root):
        self.modelo = modelo
        self.root = root
        self.exportadores = {
            "CSV": ExportadorCSV,
            "TXT": ExportadorTXT,
            "JSON": ExportadorJSON,
            "PDF": ExportadorPDF
        }

    def generar_reporte(self, formato):
        clase_exportador = self.exportadores.get(formato)

        if clase_exportador is None:
            messagebox.showwarning("Aviso", "Selecciona un formato válido.")
            return

        datos = self.modelo.get_all_products()

        if datos is None:
            messagebox.showerror(
                "Error",
                "No se pudieron consultar los productos. Revisa la conexión a MySQL."
            )
            return

        if not datos:
            messagebox.showinfo("Sin datos", "No hay productos para exportar.")
            return

        ruta = filedialog.asksaveasfilename(
            parent=self.root,
            title="Guardar reporte",
            defaultextension="." + formato.lower(),
            filetypes=[(formato + " files", "*." + formato.lower())]
        )

        if not ruta:
            return

        try:
            exportador = clase_exportador()
            exportador.exportar(datos, ruta)
            messagebox.showinfo("Listo", "El reporte se exportó correctamente.")
        except Exception as error:
            messagebox.showerror("Error", f"No se pudo exportar el reporte:\\n{error}")
