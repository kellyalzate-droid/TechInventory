TECHINVENTORY
Sistema de gestión de inventario tecnológico

1. DESCRIPCIÓN
TechInventory es una aplicación web desarrollada para gestionar
equipos tecnológicos, categorías, usuarios, préstamos y mantenimientos.

2. TECNOLOGÍAS UTILIZADAS
- Python
- Flask
- MySQL
- TiDB Cloud
- HTML
- CSS
- JavaScript
- Git y GitHub
- Render

3. ACCESO A LA APLICACIÓN
Aplicación desplegada:
https://techinventory-y5qc.onrender.com

Repositorio de código fuente:
https://github.com/kellyalzate-droid/TechInventory

4. ESTRUCTURA DEL PROYECTO
- app.py: aplicación principal Flask.
- conexion.py: conexión con la base de datos.
- crear_admin.py: creación del usuario administrador.
- schema.sql: estructura de la base de datos.
- requirements.txt: dependencias del proyecto.
- isrgrootx1.pem: certificado de conexión segura.
- templates/: plantillas HTML de la aplicación.

5. INSTALACIÓN LOCAL
1. Instalar Python y MySQL.
2. Descargar o clonar el repositorio.
3. Crear un entorno virtual.
4. Instalar las dependencias:
   pip install -r requirements.txt
5. Configurar las variables de entorno en un archivo .env.
6. Ejecutar la aplicación:
   python app.py
7. Abrir en el navegador:
   http://127.0.0.1:5000

6. BASE DE DATOS
La aplicación utiliza TiDB Cloud como base de datos en producción.
La conexión se configura mediante variables de entorno privadas.
No se deben publicar contraseñas ni credenciales en GitHub.

7. CONTROL DE VERSIONES
El código fuente se almacena en GitHub para mantener el
control de versiones y respaldar los avances del proyecto.

8. ESTADO DEL PROYECTO
La versión web se encuentra desarrollada y desplegada.
Los componentes de escritorio y móvil corresponden a entregables
independientes pendientes de desarrollo e integración.

9. SEGURIDAD
- Las credenciales se administran mediante variables de entorno.
- La conexión con la base de datos utiliza certificado SSL.
- Los archivos sensibles no deben publicarse en el repositorio.