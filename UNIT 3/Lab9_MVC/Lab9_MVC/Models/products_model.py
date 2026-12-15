from connection_db import Database_connection


class Product:
    def __init__(self):
        self.db_connection = Database_connection()

    def get_all_products(self):
        consulta = """
            SELECT id_product, name, price, stock
            FROM products
            ORDER BY id_product
        """
        return self.db_connection.ejecutar_consulta(consulta)
