\# Plan de pruebas – TechInventory



\## 1. Objetivo



Verificar el funcionamiento de los principales procesos de TechInventory mediante pruebas automatizadas, evaluando la autenticación, el control de acceso, los permisos por rol, la gestión de equipos, categorías, usuarios, préstamos, devoluciones y mantenimientos.



\## 2. Herramientas utilizadas



\- Python 3.12.10.

\- Flask 3.1.3.

\- Pytest 9.2.0.

\- Pytest-cov 7.1.0.

\- Cliente de pruebas de Flask.

\- Coverage 7.18.1.



\## 3. Alcance



Se ejecutaron 37 pruebas automatizadas que abarcan los siguientes módulos:



\- \*\*Autenticación:\*\* carga de inicio, inicio de sesión correcto e incorrecto y validación de usuarios inactivos.

\- \*\*Control de acceso:\*\* protección de rutas y restricciones según los roles Administrador, Técnico y Consulta.

\- \*\*Equipos:\*\* consulta, registro, validación de estados, edición y eliminación.

\- \*\*Categorías:\*\* creación, validación de campos y eliminación.

\- \*\*Usuarios:\*\* creación, validación de contraseña y rol, consulta y restricciones administrativas.

\- \*\*Préstamos:\*\* validación de datos, creación de préstamos y control de disponibilidad de equipos.

\- \*\*Devoluciones:\*\* registro de devoluciones, validación de préstamos inexistentes y prevención de devoluciones duplicadas.

\- \*\*Mantenimientos:\*\* creación, validación de disponibilidad, cierre y prevención de cierres duplicados.

\- \*\*Reportes:\*\* validación de acceso sin autenticación.



Las pruebas que requieren interacción con la base de datos utilizan conexiones y cursores simulados en los escenarios correspondientes. Esto permite evaluar la lógica de las rutas y las operaciones sin modificar los registros de la base de datos real.



\## 4. Casos de prueba y resultados



| Código | Caso de prueba | Resultado |

|---|---|---|

| CP-01 | Carga de página de inicio | Aprobado |

| CP-02 | Acceso al dashboard sin autenticación | Aprobado |

| CP-03 | Inicio de sesión con credenciales incorrectas | Aprobado |

| CP-04 | Inicio de sesión correcto | Aprobado |

| CP-05 | Restricción de usuario inactivo | Aprobado |

| CP-06 | Gestión de usuarios sin sesión | Aprobado |

| CP-07 | Técnico no puede gestionar usuarios | Aprobado |

| CP-08 | Consulta no puede gestionar categorías | Aprobado |

| CP-09 | Técnico puede consultar categorías | Aprobado |

| CP-10 | Administrador no puede desactivar su propia cuenta | Aprobado |

| CP-11 | Acceso a préstamos sin sesión | Aprobado |

| CP-12 | Acceso a mantenimientos sin sesión | Aprobado |

| CP-13 | Acceso a reportes sin sesión | Aprobado |

| CP-14 | Préstamo con identificador de equipo inválido | Aprobado |

| CP-15 | Préstamo sin responsable | Aprobado |

| CP-16 | Mantenimiento con identificador de equipo inválido | Aprobado |

| CP-17 | Mantenimiento sin descripción | Aprobado |

| CP-18 | Devolución exitosa | Aprobado |

| CP-19 | Devolución de préstamo inexistente | Aprobado |

| CP-20 | Prevención de devolución duplicada | Aprobado |

| CP-21 | Creación de préstamo exitosa | Aprobado |

| CP-22 | Préstamo de equipo no disponible | Aprobado |

| CP-23 | Creación de mantenimiento exitosa | Aprobado |

| CP-24 | Mantenimiento de equipo no disponible | Aprobado |

| CP-25 | Cierre de mantenimiento exitoso | Aprobado |

| CP-26 | Prevención de cierre de mantenimiento duplicado | Aprobado |

| CP-27 | Creación de categoría exitosa | Aprobado |

| CP-28 | Validación de categoría sin nombre | Aprobado |

| CP-29 | Creación de usuario con datos válidos | Aprobado |

| CP-30 | Validación de contraseña corta | Aprobado |

| CP-31 | Eliminación de categoría exitosa | Aprobado |

| CP-32 | Validación de rol de usuario inválido | Aprobado |

| CP-33 | Consulta de equipos | Aprobado |

| CP-34 | Registro de equipo exitoso | Aprobado |

| CP-35 | Edición de equipo inexistente | Aprobado |

| CP-36 | Edición con estado inválido | Aprobado |

| CP-37 | Eliminación de equipo exitosa | Aprobado |



\## 5. Resultado general



\- Total de pruebas ejecutadas: 37.

\- Pruebas aprobadas: 37.

\- Pruebas fallidas: 0.

\- Porcentaje de aprobación: 100 %.

\- Cobertura de código de `app.py`: 55 %.

\- Tiempo de ejecución de la prueba con cobertura: 1,72 segundos.



La cobertura se calculó mediante Pytest-cov y Coverage. El resultado indica que las pruebas ejecutaron el 55 % de las instrucciones medibles del archivo `app.py`.



\## 6. Evidencias



Se generó un informe de cobertura en formato HTML mediante el siguiente comando:



`python -m pytest pruebas/test\_app.py --cov=app --cov-report=html`



El informe se encuentra en la carpeta local `htmlcov`, en el archivo `index.html`.



También se configuró un flujo de integración continua mediante GitHub Actions para ejecutar las pruebas automatizadas cuando se realizan cambios en el repositorio.



Repositorio del proyecto: https://github.com/kellyalzate-droid/TechInventory



\## 7. Conclusión



Los resultados de las pruebas automatizadas muestran que los 37 escenarios evaluados fueron aprobados, sin registrar fallos durante la última ejecución.



Las pruebas permitieron validar aspectos importantes del sistema, como la autenticación, los permisos por rol, la gestión de equipos y categorías, y los procesos de préstamos, devoluciones y mantenimientos.



La cobertura obtenida del 55 % representa una medición parcial del código de la aplicación. Aunque los resultados son favorables, todavía existen secciones que requieren pruebas adicionales para ampliar la cobertura y fortalecer la validación de la calidad del software.



La automatización de las pruebas y su integración con GitHub Actions permiten realizar verificaciones repetibles durante el desarrollo y mantenimiento de TechInventory.

