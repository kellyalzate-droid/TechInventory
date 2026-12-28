# TechInventory
### Sistema de gestión de inventario tecnológico

## 1. Descripción del proyecto

TechInventory es un sistema de gestión de inventario tecnológico desarrollado para facilitar el control y seguimiento de los recursos tecnológicos de una organización.

Permite administrar equipos, categorías, usuarios, préstamos, devoluciones y mantenimientos, centralizando la información en una base de datos.

El proyecto cuenta con tres entornos de uso: aplicación web, aplicación de escritorio y aplicación móvil.

## 2. Objetivos

- Gestionar los equipos tecnológicos.
- Administrar usuarios y categorías.
- Controlar préstamos y devoluciones.
- Registrar mantenimientos.
- Consultar información del inventario.
- Facilitar el seguimiento y control de los activos tecnológicos.

## 3. Tecnologías utilizadas

- Python.
- Flask.
- Tkinter.
- MySQL Connector.
- TiDB Cloud.
- HTML, CSS y JavaScript.
- Capacitor y Android.
- Git y GitHub.
- Render.
- OpenPyXL.

## 4. Acceso al proyecto

**Aplicación web:**

https://techinventory-y5qc.onrender.com

**Repositorio de código fuente:**

https://github.com/kellyalzate-droid/TechInventory

**Aplicación móvil:**

El APK se encuentra en `mobile/entregables/TechInventory.apk`.

## 5. Estructura del proyecto

```text
TechInventory/
├── desktop/
├── documentacion/
├── metricas/
├── mobile/
│   ├── android/
│   ├── entregables/
│   ├── www/
│   ├── capacitor.config.json
│   └── package.json
├── pruebas/
├── templates/
├── uml/
├── app.py
├── conexion.py
├── crear_admin.py
├── importar_datos.py
├── schema.sql
├── requirements.txt
├── README.md
└── .gitignore
```

## 6. Requisitos

- Python 3.
- Git.
- Acceso a internet.
- Acceso configurado a la base de datos TiDB Cloud.
- Dependencias incluidas en `requirements.txt`.
- Android Studio y Node.js para reconstruir la aplicación móvil.

## 7. Instalación y configuración

### 7.1 Descargar el proyecto

```bash
git clone https://github.com/kellyalzate-droid/TechInventory.git
cd TechInventory
```

### 7.2 Crear el entorno virtual

```powershell
python -m venv venv
```

### 7.3 Instalar dependencias

```powershell
pip install -r requirements.txt
```

### 7.4 Configurar la base de datos

Crear un archivo `.env` en la carpeta principal con las credenciales correspondientes:

```env
DB_HOST=tu_host
DB_PORT=4000
DB_USER=tu_usuario
DB_PASSWORD=tu_contrasena
DB_NAME=techinventory
DB_SSL_CA=isrgrootx1.pem
```

Los valores deben corresponder a las credenciales privadas de TiDB Cloud.

El certificado SSL debe estar disponible localmente. No publicar credenciales ni certificados privados en el repositorio.

## 8. Aplicación web

Ejecutar desde la carpeta principal:

```powershell
python app.py
```

Abrir en el navegador:

```text
http://127.0.0.1:5000
```

La aplicación también está desplegada en Render.

## 9. Aplicación de escritorio

La aplicación de escritorio utiliza Python y Tkinter.

Para ejecutarla desde la carpeta principal:

```powershell
cd desktop
..\venv\Scripts\python.exe main.py
```

El ejecutable generado se encuentra en:

```text
dist/TechInventoryDesktop/TechInventoryDesktop.exe
```

La aplicación requiere su configuración local de conexión a la base de datos.

## 10. Aplicación móvil

La aplicación móvil fue desarrollada mediante Capacitor y Android.

El APK generado se encuentra en:

```text
mobile/entregables/TechInventory.apk
```

Para instalarla, transferir el APK a un dispositivo Android y autorizar su instalación cuando el dispositivo lo solicite.

La aplicación móvil utiliza una vista WebView que carga la aplicación web desplegada en Render. Por esta razón requiere conexión a internet.

Para sincronizar o reconstruir el proyecto Android:

```powershell
cd mobile
npm.cmd install
npx.cmd cap sync android
```

## 11. Base de datos

El proyecto utiliza TiDB Cloud, compatible con MySQL.

El archivo `schema.sql` contiene la estructura de las tablas del sistema.

La conexión se administra desde `conexion.py`, utilizando variables de entorno y certificado SSL.

## 12. Seguridad

El proyecto contempla:

- Uso de variables de entorno para las credenciales.
- Conexión segura mediante SSL.
- Validación de usuarios.
- Almacenamiento de contraseñas mediante hash.
- Exclusión de archivos sensibles del control de versiones.

## 13. Control de versiones

El código fuente se administra mediante Git y GitHub.

Repositorio:

https://github.com/kellyalzate-droid/TechInventory

## 14. Estado del proyecto

| Componente | Estado |
|---|---|
| Aplicación web | Desarrollada y desplegada |
| Base de datos TiDB Cloud | Configurada |
| Aplicación de escritorio | Desarrollada |
| Aplicación móvil | APK generado e instalado |
| Integración con base de datos | Configurada |
| Repositorio GitHub | Disponible |
| Documentación | En actualización |

## 15. Conclusión

TechInventory integra diferentes tecnologías de desarrollo para ofrecer una solución orientada al control de inventarios tecnológicos.

El proyecto permite centralizar la información de los activos, facilitar su administración y mejorar el seguimiento de préstamos y mantenimientos, con una estructura preparada para continuar incorporando funcionalidades.