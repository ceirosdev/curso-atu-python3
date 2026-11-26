import os

import psycopg
from dotenv import load_dotenv


# Cargar las variables del archivo .env
load_dotenv()

# Obtener los parámetros de conexión
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}


def comprobar_conexion():
    try:
        with psycopg.connect(**DB_CONFIG) as conexion:
            with conexion.cursor() as cursor:
                cursor.execute("""
                    SELECT
                        version(),
                        current_database(),
                        current_user,
                        current_timestamp;
                """)

                resultado = cursor.fetchone()

                print("¡Conexión establecida correctamente!")
                print(f"\nServidor: {resultado[0]}")
                print(f"Base de datos: {resultado[1]}")
                print(f"Usuario: {resultado[2]}")
                print(f"Fecha y hora: {resultado[3]}")

    except psycopg.Error as error:
        print("No se pudo conectar con PostgreSQL.")
        print(f"Detalles: {error}")


if __name__ == "__main__":
    comprobar_conexion()
