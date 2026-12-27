# TechInventory
### Sistema de gestión de inventario tecnológico

## 1. Descripción del proyecto

TechInventory es un sistema de gestión de inventario tecnológico desarrollado para facilitar el control y seguimiento de los recursos tecnológicos de una organización.

Permite administrar equipos, categorías, usuarios, préstamos y mantenimientos, centralizando la información en una base de datos.

El proyecto contempla diferentes modalidades de uso: aplicación web y aplicación de escritorio.

## 2. Objetivos

- Gestionar los equipos tecnológicos.
- Administrar usuarios y categorías.
- Controlar préstamos y devoluciones.
- Registrar mantenimientos.
- Consultar información del inventario.
- Facilitar el seguimiento y control de los activos tecnológicos.

## 3. Tecnologías utilizadas

- Python 3.12
- Flask
- Tkinter
- MySQL Connector
- TiDB Cloud
- HTML
- CSS
- JavaScript
- Git y GitHub
- Render
- OpenPyXL

## 4. Acceso al proyecto

**Aplicación web:**

https://techinventory-y5qc.onrender.com

**Repositorio de código fuente:**

https://github.com/kellyalzate-droid/TechInventory

## 5. Estructura del proyecto

```text
TechInventory/
│
├── desktop/
│   ├── main.py
│   ├── dashboard.py
│   ├── db.py
│   └── prueba_db.py
│
├── documentacion/
├── metricas/
├── mobile/
├── pruebas/
├── templates/
├── uml/
│
├── app.py
├── conexion.py
├── crear_admin.py
├── importar_datos.py
├── schema.sql
├── requirements.txt
├── isrgrootx1.pem
├── README.md
└── .gitignore
```

## 6. Requisitos para la instalación

- Python 3.12 o compatible.
- Git.
- Acceso a la base de datos TiDB Cloud.
- Certificado SSL de conexión.
- Dependencias incluidas en `requirements.txt`.

## 7. Instalación y configuración

### 7.1. Descargar el proyecto

```bash
git clone https://github.com/kellyalzate-droid/TechInventory.git
cd TechInventory
```

### 7.2. Crear el entorno virtual

En Windows:

```powershell
python -m venv venv
```

Activarlo:

```powershell
.\venv\Scripts\Activate.ps1
```

### 7.3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 7.4. Configurar las variables de entorno

Crear un archivo `.env` en la carpeta principal del proyecto y configurar las credenciales de conexión:

```env
DB_HOST=tu_host
DB_PORT=4000
DB_USER=tu_usuario
DB_PASSWORD=tu_contraseña
DB_NAME=techinventory
DB_SSL_CA=isrgrootx1.pem
```

Los valores deben corresponder a las credenciales privadas de TiDB Cloud.

**Importante:** el archivo `.env` contiene información sensible y no debe publicarse en GitHub.

## 8. Ejecución de la aplicación web

Desde la carpeta principal:

```bash
python app.py
```

Abrir en el navegador:

```text
http://127.0.0.1:5000
```

La aplicación web también se encuentra desplegada en Render.

## 9. Ejecución de la aplicación de escritorio

Desde PowerShell, ingresar a la carpeta desktop:

```powershell
cd desktop
```

Ejecutar:

```powershell
..\venv\Scripts\python.exe main.py
```

La aplicación de escritorio permite acceder al sistema mediante una interfaz gráfica y conectarse a la base de datos compartida.

## 10. Base de datos

El proyecto utiliza TiDB Cloud, un servicio de base de datos compatible con MySQL.

El archivo `schema.sql` contiene la estructura de las tablas del sistema.

La conexión se realiza mediante `conexion.py`, utilizando variables de entorno y un certificado SSL para proteger la comunicación.

## 11. Seguridad

El proyecto contempla las siguientes medidas:

- Uso de variables de entorno para las credenciales.
- Conexión segura mediante SSL.
- Validación de usuarios.
- Almacenamiento seguro de contraseñas mediante hash.
- Exclusión de archivos sensibles del control de versiones.

## 12. Control de versiones

El código fuente se administra mediante Git y GitHub.

Repositorio:

https://github.com/kellyalzate-droid/TechInventory

Esto permite conservar los cambios, respaldar el desarrollo y mantener organizada la evolución del proyecto.

## 13. Estado actual del proyecto

| Componente | Estado |
|---|---|
| Aplicación web | Desarrollada y desplegada |
| Base de datos TiDB Cloud | Configurada |
| Aplicación de escritorio | Desarrollada |
| Conexión entre aplicaciones y base de datos | Configurada |
| Repositorio GitHub | Disponible y actualizado |
| Documentación | En proceso de actualización |
| Aplicación móvil | Pendiente de desarrollo |

## 14. Conclusión

TechInventory integra herramientas de desarrollo de software y gestión de bases de datos para ofrecer una solución orientada al control de inventarios tecnológicos.

El proyecto permite centralizar la información de los activos, facilitar su administración y mejorar el seguimiento de préstamos y mantenimientos, con una estructura preparada para continuar incorporando funcionalidades.