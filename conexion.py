
import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()

def conectar_db():
    try:
        conexion = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "techinventory_user"),
            password=os.getenv("DB_PASSWORD", "TechInv2026*"),
            database=os.getenv("DB_NAME", "techinventory"),
            port=int(os.getenv("DB_PORT", "3306"))
        )

        return conexion

    except Error as error:
        print(f"Error al conectar con MySQL: {error}")
        return None


if __name__ == "__main__":
    conexion = conectar_db()

    if conexion and conexion.is_connected():
        print("¡Conexión exitosa con TechInventory!")
        conexion.close()
