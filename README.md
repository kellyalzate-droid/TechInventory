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

- Python 3.
- Flask.
- Tkinter.
- HTML y CSS.
- MySQL / TiDB Cloud.
- Capacitor.
- Android Studio.
- Git y GitHub.

## 4. Arquitectura del sistema

El sistema utiliza una base de datos centralizada en TiDB Cloud, compatible con MySQL.

Los entornos web y escritorio se conectan a la base de datos para consultar y administrar la información. La aplicación móvil utiliza Capacitor para cargar la aplicación web desplegada.

## 5. Funcionalidades principales

- Inicio de sesión y control de acceso por roles.
- Panel principal o dashboard.
- Registro, consulta, edición y eliminación de equipos.
- Administración de categorías.
- Administración y activación de usuarios.
- Registro de préstamos.
- Registro de devoluciones.
- Gestión de mantenimientos.
- Consulta de reportes.
- Importación de equipos desde Excel.

## 6. Entornos de ejecución

| Entorno | Tecnología | Estado |
|---|---|---|
| Aplicación web | Python y Flask | Desarrollada y desplegada |
| Aplicación de escritorio | Python y Tkinter | Desarrollada y probada |
| Aplicación móvil | Android y Capacitor | APK generado e instalado |

## 7. Aplicación web

La aplicación web se encuentra desplegada en Render.

Enlace: https://techinventory-y5qc.onrender.com

Para ejecutarla localmente, desde la carpeta principal:

```powershell
.\venv\Scripts\python.exe app.py
```

Abrir en el navegador:

http://127.0.0.1:5000

## 8. Aplicación de escritorio

La aplicación de escritorio utiliza Python y Tkinter.

Desde PowerShell, ingresar a la carpeta principal y ejecutar:

```powershell
cd desktop
..\venv\Scripts\python.exe main.py
```

También se generó un ejecutable de Windows mediante PyInstaller.

## 9. Aplicación móvil

La aplicación móvil fue construida utilizando Capacitor y Android Studio.

El proyecto genera un archivo APK instalable en dispositivos Android. La aplicación utiliza una vista web que carga el sistema publicado en Render.

Archivo APK:

`mobile/entregables/TechInventory.apk`

## 10. Base de datos

El proyecto utiliza TiDB Cloud, un servicio de base de datos compatible con MySQL.

El archivo `schema.sql` contiene la estructura de las siguientes tablas:

- usuarios
- categorias
- equipos
- prestamos
- mantenimientos

La conexión se realiza mediante `conexion.py`, utilizando variables de entorno y un certificado SSL para proteger la comunicación.

## 11. Seguridad

El proyecto contempla las siguientes medidas:

- Uso de variables de entorno para las credenciales.
- Conexión segura mediante SSL.
- Validación de usuarios.
- Almacenamiento de contraseñas mediante hash.
- Control de acceso según roles.
- Exclusión de archivos sensibles del control de versiones.

## 12. Documentación y diagramas

Los diagramas UML y la documentación del proyecto se encuentran en las carpetas correspondientes del repositorio.

La carpeta `uml` contiene:

- Diagrama de casos de uso.
- Diagrama entidad-relación.
- Diagrama de actividad.
- Diagrama de arquitectura.

## 13. Control de versiones

El código fuente se administra mediante Git y GitHub.

Repositorio:

https://github.com/kellyalzate-droid/TechInventory

El repositorio permite conservar los cambios, respaldar el desarrollo y mantener organizada la evolución del proyecto.

## 14. Estado actual del proyecto

| Componente | Estado |
|---|---|
| Aplicación web | Desarrollada y desplegada |
| Base de datos TiDB Cloud | Configurada |
| Aplicación de escritorio | Desarrollada y probada |
| Aplicación móvil | APK generado e instalado |
| Integración con la base de datos | Configurada |
| Repositorio GitHub | Disponible y actualizado |
| Diagramas UML | Documentados |
| Evidencias y métricas de calidad | En proceso de documentación |

## 15. Conclusión

TechInventory integra diferentes tecnologías de desarrollo de software para ofrecer una solución orientada al control de inventarios tecnológicos.

El sistema permite centralizar la información de los activos, facilitar su administración y mejorar el seguimiento de préstamos y mantenimientos.

El proyecto cuenta con tres entornos de uso: web, escritorio y móvil, y una base de datos centralizada que permite mantener la información organizada.
