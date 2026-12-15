import mysql.connector
from mysql.connector import Error


class Database_connection:
    def __init__(self):
        self.conexion = None

    def conectar(self):
        try:
            self.conexion = mysql.connector.connect(
                host="localhost",
                user="root",
                password="TU_CONTRASENA",
                database="TU_BASE_DE_DATOS"
            )
            return self.conexion
        except Error as error:
            print("Error al conectar con la base de datos:", error)
            return None

    def ejecutar_consulta(self, consulta):
        conexion = self.conectar()
        if conexion is None:
            return None

        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(consulta)
            resultados = cursor.fetchall()
            cursor.close()
            return resultados
        except Error as error:
            print("Error al ejecutar la consulta:", error)
            return None
        finally:
            if conexion and conexion.is_connected():
                conexion.close()
