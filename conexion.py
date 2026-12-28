
import os
import sys
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

# Cuando se ejecuta como .exe, busca la configuración
# junto al ejecutable. Cuando se ejecuta con Python,
# la busca en la carpeta principal del proyecto.
if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ARCHIVO_ENV = os.path.join(BASE_DIR, ".env")
load_dotenv(ARCHIVO_ENV)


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
            ssl_verify_identity=True,
            connection_timeout=15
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
