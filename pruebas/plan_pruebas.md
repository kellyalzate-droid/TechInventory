# Plan de pruebas – TechInventory

## 1. Objetivo

Verificar el funcionamiento de los procesos de autenticación, control de acceso y permisos por rol de TechInventory mediante pruebas automatizadas con pytest y el cliente de pruebas de Flask.

## 2. Herramientas utilizadas

- Python 3.12.10.
- Flask 3.1.3.
- Pytest 9.2.0.
- Cliente de pruebas de Flask.

## 3. Alcance

Se evaluaron diez escenarios:

1. Carga de la página de inicio.
2. Restricción de acceso al dashboard sin autenticación.
3. Inicio de sesión con credenciales incorrectas.
4. Inicio de sesión con credenciales válidas.
5. Restricción de acceso para usuarios inactivos.
6. Restricción de acceso a la gestión de usuarios sin iniciar sesión.
7. Restricción de gestión de usuarios para el rol Técnico.
8. Restricción de acceso a categorías para el rol Consulta.
9. Acceso permitido a categorías para el rol Técnico.
10. Restricción para que un Administrador no pueda desactivar su propia cuenta.

Las consultas a la base de datos se simularon en los escenarios correspondientes para evitar modificaciones en la base de datos real.

## 4. Casos de prueba y resultados

| Código | Caso de prueba | Resultado |
|---|---|---|
| CP-01 | Carga de página de inicio | Aprobado |
| CP-02 | Acceso al dashboard sin sesión | Aprobado |
| CP-03 | Credenciales incorrectas | Aprobado |
| CP-04 | Inicio de sesión correcto | Aprobado |
| CP-05 | Usuario inactivo | Aprobado |
| CP-06 | Gestión de usuarios sin sesión | Aprobado |
| CP-07 | Técnico no puede gestionar usuarios | Aprobado |
| CP-08 | Consulta no puede gestionar categorías | Aprobado |
| CP-09 | Técnico puede consultar categorías | Aprobado |
| CP-10 | Administrador no puede desactivar su propia cuenta | Aprobado |

## 5. Resultado general

- Total de casos ejecutados: 10.
- Casos aprobados: 10.
- Casos fallidos: 0.
- Porcentaje de aprobación: 100 %.
- Tiempo de ejecución de la segunda prueba: 1.79 segundos.

## 6. Conclusión

En la segunda ejecución se aprobaron los diez casos de prueba automatizados.

Los resultados evidencian que los escenarios evaluados de autenticación, protección de rutas y control de permisos por rol presentan el comportamiento esperado.

Estas pruebas constituyen una validación parcial de la calidad del software. Se requiere ampliar la evaluación a los módulos de equipos, categorías, usuarios, préstamos, devoluciones, mantenimientos y reportes, incluyendo pruebas de integración con la base de datos.