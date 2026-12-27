TECHINVENTORY - VERSION WEB INTEGRADA
=====================================

1. Haz una copia de seguridad de tu carpeta actual antes de copiar archivos.
2. Conserva tu entorno virtual venv si ya lo tienes.
3. Copia app.py, conexion.py, crear_admin.py y la carpeta templates al proyecto.
4. En conexion.py escribe localmente la contraseña de MySQL de techinventory_user.
   No compartas esa contraseña ni la subas al repositorio.
5. En MySQL Workbench abre schema.sql y ejecútalo sobre la base techinventory.
   El script usa CREATE TABLE IF NOT EXISTS y no borra las tablas existentes.
   IMPORTANTE: si tus tablas existentes tienen tipos/columnas diferentes, revisa
   DESCRIBE usuarios, DESCRIBE categorias, DESCRIBE equipos antes de usar.
6. Instala dependencias:
   .\venv\Scripts\python.exe -m pip install -r requirements.txt
7. Si aún no existe un administrador, ejecuta:
   .\venv\Scripts\python.exe crear_admin.py
   Si getpass no funciona en la terminal de VS Code, ejecuta en CMD o PowerShell
   externo; la contraseña no se muestra mientras se escribe.
8. Inicia:
   .\venv\Scripts\python.exe app.py
9. Abre http://127.0.0.1:5000

ROLES
- Administrador: usuarios, categorías, equipos y administración.
- Tecnico: equipos, categorías y cierre de mantenimientos.
- Consulta: consulta general y reportes.

NOTAS
- Este paquete es la versión web funcional inicial. No genera por sí solo el
  instalador Windows .exe ni la aplicación Android .apk; esos son entregables
  separados que se desarrollarán reutilizando la lógica y la base de datos.
- Cambia app.secret_key por un valor largo y privado antes de desplegar.
- No uses el servidor debug de Flask en producción.
- Para un proyecto académico, documenta las pruebas y verifica cada flujo.
