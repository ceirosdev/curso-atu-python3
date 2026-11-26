import os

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