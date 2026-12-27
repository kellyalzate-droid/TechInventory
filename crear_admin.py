from conexion import conectar_db
from werkzeug.security import generate_password_hash
import getpass

print("=== CREAR ADMINISTRADOR TECHINVENTORY ===")
nombre = input("Nombre: ").strip()
correo = input("Correo: ").strip().lower()
clave = getpass.getpass("Contraseña (mínimo 8 caracteres): ")

if not nombre or not correo or len(clave) < 8:
    raise SystemExit("Completa los datos. La contraseña debe tener mínimo 8 caracteres.")

conn = conectar_db()
if conn is None:
    raise SystemExit("No fue posible conectar con MySQL.")

cur = conn.cursor()
try:
    cur.execute("""INSERT INTO usuarios (nombre,correo,contrasena,rol,estado)
                   VALUES (%s,%s,%s,'Administrador',TRUE)""",
                (nombre, correo, generate_password_hash(clave)))
    conn.commit()
    print("Administrador creado correctamente.")
except Exception as e:
    conn.rollback()
    print("No se pudo crear el administrador:", e)
finally:
    cur.close()
    conn.close()
