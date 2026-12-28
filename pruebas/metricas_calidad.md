# Métricas de calidad – TechInventory

## 1. Objetivo

Registrar y analizar los resultados cuantitativos obtenidos durante las pruebas automatizadas de TechInventory, con el propósito de evaluar la calidad del software mediante indicadores de aprobación, fallos, tiempo de ejecución y cobertura del código.

## 2. Herramientas de medición

- Python 3.12.10.
- Flask 3.1.3.
- Pytest 9.2.0.
- Pytest-cov 7.1.0.
- Coverage 7.18.1.
- Sistema operativo Windows.

## 3. Evolución de las pruebas automatizadas

Durante el desarrollo se amplió progresivamente la cantidad de escenarios evaluados.

| Ejecución | Pruebas ejecutadas | Aprobadas | Fallidas | Aprobación |
|---|---:|---:|---:|---:|
| Primera | 5 | 5 | 0 | 100 % |
| Segunda | 10 | 10 | 0 | 100 % |
| Tercera | 24 | 24 | 0 | 100 % |
| Cuarta | 26 | 26 | 0 | 100 % |
| Quinta | 32 | 32 | 0 | 100 % |
| Final | 37 | 37 | 0 | 100 % |

La evolución evidencia la ampliación progresiva de las pruebas desde los escenarios iniciales de autenticación y permisos hasta las operaciones de equipos, categorías, usuarios, préstamos, devoluciones y mantenimientos.

## 4. Resultados finales de ejecución

En la última ejecución se obtuvieron los siguientes resultados:

| Indicador | Resultado |
|---|---:|
| Pruebas ejecutadas | 37 |
| Pruebas aprobadas | 37 |
| Pruebas fallidas | 0 |
| Pruebas omitidas | 0 |
| Porcentaje de aprobación | 100 % |
| Porcentaje de fallos | 0 % |
| Tiempo de ejecución sin cobertura | 1,37 segundos |
| Tiempo de ejecución con cobertura | 1,72 segundos |

## 5. Cobertura del código

Se utilizó Pytest-cov para medir la cobertura del archivo principal `app.py`.

| Indicador | Resultado |
|---|---:|
| Instrucciones medibles | 528 |
| Instrucciones ejecutadas | 289 |
| Instrucciones no ejecutadas | 239 |
| Cobertura obtenida | 55 % |

La cobertura representa la proporción de instrucciones ejecutadas durante las pruebas automatizadas respecto al total de instrucciones medibles del archivo `app.py`.

El resultado muestra que todavía existen secciones del código que no han sido recorridas por las pruebas, por lo que se pueden ampliar los escenarios para fortalecer la validación.

## 6. Cálculo de indicadores

**Porcentaje de aprobación**

(Pruebas aprobadas / Pruebas ejecutadas) × 100

(37 / 37) × 100 = 100 %

**Porcentaje de fallos**

(Pruebas fallidas / Pruebas ejecutadas) × 100

(0 / 37) × 100 = 0 %

**Cobertura del código**

(Instrucciones ejecutadas / Instrucciones medibles) × 100

(289 / 528) × 100 ≈ 55 %

## 7. Análisis de resultados

Los resultados finales muestran que los 37 escenarios automatizados fueron aprobados, sin registrar fallos.

Las pruebas permitieron evaluar procesos de autenticación, restricciones de acceso por rol, gestión de equipos y categorías, administración de usuarios y operaciones de préstamos, devoluciones y mantenimientos.

La cobertura del 55 % evidencia que las pruebas recorrieron más de la mitad de las instrucciones medibles del archivo principal. Aunque el porcentaje de aprobación fue del 100 %, esto no significa que se haya validado la totalidad del código ni todos los escenarios posibles.

## 8. Limitaciones

- Las operaciones de base de datos fueron simuladas en los escenarios correspondientes; por tanto, estas pruebas no representan una validación completa de integración contra la base de datos real.
- La cobertura medida corresponde al archivo `app.py`, no a la totalidad del proyecto.
- No se han realizado pruebas de carga ni mediciones especializadas de rendimiento.
- Existen instrucciones que todavía no han sido ejecutadas por las pruebas automatizadas.
- Los resultados corresponden a los escenarios documentados y ejecutados.

## 9. Evidencias

Se generó un informe HTML de cobertura mediante el comando:

`python -m pytest pruebas/test_app.py --cov=app --cov-report=html`

El archivo generado es `htmlcov/index.html`, ubicado en la carpeta local `htmlcov`.

También se configuró GitHub Actions para ejecutar automáticamente las pruebas cuando se realizan cambios en el repositorio.

Repositorio del proyecto:

https://github.com/kellyalzate-droid/TechInventory

## 10. Conclusión

Las métricas obtenidas muestran resultados favorables en los escenarios evaluados de TechInventory, con un porcentaje de aprobación del 100 % y una cobertura del 55 % en el archivo principal.

La ampliación progresiva de las pruebas permitió evaluar más funcionalidades y reglas de negocio del sistema. Sin embargo, la cobertura obtenida también permite identificar oportunidades de mejora para fortalecer la calidad del producto.

Se recomienda continuar ampliando las pruebas automatizadas, validar las operaciones contra la base de datos real en un entorno controlado y realizar pruebas adicionales de rendimiento y seguridad.