
import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

load_dotenv(os.path.join(BASE_DIR, ".env"))


def conectar_db():
    try:
        certificado = os.getenv("DB_SSL_CA") or os.path.join(
            BASE_DIR, "isrgrootx1.pem"
        )

        if not os.path.isabs(certificado):
            certificado = os.path.join(BASE_DIR, certificado)

        conexion = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", "4000")),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),
            ssl_ca=certificado,
            ssl_verify_cert=True,
            ssl_verify_identity=True
        )

        return conexion

    except Error as error:
        print(f"Error al conectar con TiDB: {error}")
        return None


if __name__ == "__main__":
    conexion = conectar_db()

    if conexion and conexion.is_connected():
        print("¡Conexión exitosa con TiDB Cloud!")
        conexion.close()
