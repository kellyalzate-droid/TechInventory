# Métricas de calidad – TechInventory

## 1. Objetivo

Registrar los resultados cuantitativos obtenidos durante las ejecuciones de pruebas automatizadas del sistema TechInventory, con el propósito de evaluar los escenarios de autenticación, control de acceso y permisos por rol.

## 2. Herramientas de medición

- Python 3.12.10.
- Pytest 9.2.0.
- Flask 3.1.3.
- Sistema operativo Windows.

## 3. Resultados de ejecución

| Indicador | Primera ejecución | Segunda ejecución |
|---|---:|---:|
| Pruebas ejecutadas | 5 | 10 |
| Pruebas aprobadas | 5 | 10 |
| Pruebas fallidas | 0 | 0 |
| Pruebas omitidas | 0 | 0 |
| Tiempo de ejecución | 4.02 segundos | 1.79 segundos |
| Porcentaje de aprobación | 100 % | 100 % |

## 4. Cálculo de indicadores

**Porcentaje de aprobación:**

(Pruebas aprobadas / Pruebas ejecutadas) × 100

(10 / 10) × 100 = 100 %

**Porcentaje de fallos:**

(Pruebas fallidas / Pruebas ejecutadas) × 100

(0 / 10) × 100 = 0 %

## 5. Análisis de resultados

En la segunda ejecución se evaluaron diez escenarios automatizados, obteniendo diez pruebas aprobadas y cero fallidas.

El porcentaje de aprobación fue del 100 % para los escenarios evaluados.

Se amplió la validación inicial incorporando controles de acceso según los roles Administrador, Técnico y Consulta, así como la protección de operaciones administrativas.

## 6. Limitaciones

- Las consultas a la base de datos fueron simuladas en los escenarios que lo requerían.
- No se ha medido todavía la cobertura total del código.
- No se han evaluado todos los módulos funcionales.
- No se han realizado pruebas de carga ni mediciones de rendimiento.
- Los resultados corresponden únicamente a los escenarios automatizados documentados.

## 7. Conclusión

Los resultados obtenidos evidencian un comportamiento satisfactorio en los diez escenarios automatizados de autenticación y control de acceso.

La ampliación de las pruebas permitió verificar restricciones por rol y reglas de seguridad adicionales. Se recomienda continuar con la evaluación de los módulos funcionales y las operaciones conectadas a la base de datos.