import psycopg2

from ejercicios_con_docker.postgre_sql_pg_admin.shared_db import DB_CONFIG


class Articulos:

    def abrir(self):
        conexion = psycopg2.connect(**DB_CONFIG)
        return conexion

    def alta(self, datos):
        cone = self.abrir()
        cursor = cone.cursor()
        sql = "insert into articulos(descripcion, precio) values (%s,%s)"
        cursor.execute(sql, datos)
        cone.commit()

    def consulta(self, datos):
        cone = self.abrir()
        cursor = cone.cursor()
        sql = "select descripcion, precio from articulos where codigo=%s"
        cursor.execute(sql, datos)
        return cursor.fetchall()

    def recuperar_todos(self):
        cone = self.abrir()
        cursor = cone.cursor()
        sql = "select codigo, descripcion, precio from articulos"
        cursor.execute(sql)
        return cursor.fetchall()

    # Función agredada para modificar las tablas
    def modificacion(self, datos):
        cone = self.abrir()
        cursor = cone.cursor()

        sql = """
            UPDATE articulos
            SET descripcion = %s, precio = %s
            WHERE codigo = %s
        """

        cursor.execute(sql, datos)
        cone.commit()

        cursor.close()
        cone.close()
