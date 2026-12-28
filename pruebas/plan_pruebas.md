
# Plan de pruebas – TechInventory

## 1. Objetivo

Verificar el funcionamiento de los procesos de autenticación y control de acceso de TechInventory mediante pruebas automatizadas con pytest y el cliente de pruebas de Flask.

## 2. Herramientas utilizadas

- Python 3.12.10.
- Flask 3.1.3.
- Pytest 9.2.0.
- Cliente de pruebas de Flask.

## 3. Alcance

Se evaluaron cinco escenarios:

1. Carga de la página de inicio.
2. Restricción de acceso al dashboard sin autenticación.
3. Inicio de sesión con credenciales incorrectas.
4. Inicio de sesión con credenciales válidas.
5. Restricción de acceso para usuarios inactivos.

Las consultas de autenticación se simularon durante estas pruebas para evitar modificaciones en la base de datos real.

## 4. Resultados

| Código | Caso de prueba | Resultado |
|---|---|---|
| CP-01 | Carga de página de inicio | Aprobado |
| CP-02 | Acceso al dashboard sin sesión | Aprobado |
| CP-03 | Credenciales incorrectas | Aprobado |
| CP-04 | Inicio de sesión correcto | Aprobado |
| CP-05 | Usuario inactivo | Aprobado |

## 5. Conclusión

En la primera ejecución se aprobaron los cinco casos de prueba. Los resultados muestran que los escenarios de autenticación y protección de rutas evaluados tuvieron el comportamiento esperado.

Estas pruebas constituyen una primera validación automatizada. Se requiere ampliar la evaluación a los módulos de equipos, categorías, usuarios, préstamos, devoluciones, mantenimientos y reportes.
