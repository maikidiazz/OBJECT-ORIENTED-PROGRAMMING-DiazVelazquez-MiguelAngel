LABORATORIO 9 - EXPORTAR PRODUCTOS

Estructura:
- main.py
- connection_db.py
- Models/products_model.py
- Models/exportadores.py
- Controller/reportes_controller.py
- Views/home_view.py

1. Instala las dependencias en tu entorno virtual:

   pip install mysql-connector-python fpdf

2. Abre connection_db.py y cambia:
   - password="TU_CONTRASENA"
   - database="TU_BASE_DE_DATOS"

3. La base de datos debe tener una tabla llamada products con estas columnas:
   - id_product
   - name
   - price
   - stock

4. Ejecuta el programa:

   python main.py

5. Selecciona CSV, TXT, JSON o PDF y presiona "Exportar reporte".

NOTA:
Este proyecto usa el método exportar() en las clases exportadoras,
igual que el ejemplo de referencia de Fer. La consulta espera que
MySQL devuelva los productos como diccionarios.
