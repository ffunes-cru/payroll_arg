# Dónde está cada cosa

Punto de partida para quien liquida sueldos: en qué menú se hace cada tarea y qué significan las palabras que
usa esta guía. Para liquidar hace falta el permiso Haberes: Administrador (ver
[Dar permisos a los usuarios](../administracion/usuarios.md)).

:::{important}
El módulo está en revisión. Las notas de cada página marcan los problemas conocidos, con su identificador de la
[revisión](../revision.md), que hay que controlar a mano hasta que se arreglen.
:::

## Menús

| Tarea | Menú |
|---|---|
| Liquidar quincenas, meses, vacaciones, SAC y finales | **Haberes ‣ Procesamiento de liquidaciones** |
| Ver o buscar recibos sueltos | **Haberes ‣ Liquidaciones del empleado** |
| Convenios, categorías, obras sociales y tablas AFIP | **Haberes ‣ Nómina Argentina** |
| Escalas, acumuladores y F.572 de Ganancias | **Haberes ‣ Nómina Argentina**, menús que empiezan con Ganancias |
| Importar o exportar empleados en Excel | **Haberes ‣ Nómina Argentina ‣ Importar / Exportar Empleados** |
| Empleados y contratos | **Empleados** |
| Vacaciones y licencias | **Ausencias** |
| Fichadas | **Asistencias** |
| Alícuotas, tope, detracción y seguros | **Ajustes ‣ Compañías**, pestaña **Nómina Argentina (ARCA / AFIP)** |

## Palabras de la guía

- **Lote**: una liquidación, por ejemplo "1° Quincena Agosto 2026", con un recibo por empleado.
- **Novedad**: un dato variable del período (horas, días, importes) que el recibo usa para calcular.
- **Jornalizado**: cobra por hora y se liquida por quincena.
- **Mensualizado**: cobra un sueldo fijo y se liquida por mes.

Más términos en el [glosario](../conceptos.md#glosario).

## El recorrido de una liquidación

1. [Dar de alta a los empleados](empleados-alta.md), uno por uno o [desde una planilla](empleados-importar.md).
2. [Cargar las vacaciones](vacaciones-cargar.md) aprobadas del período.
3. [Liquidar la quincena o el mes](quincena.md).
4. [Cargar las novedades](novedades.md) en el lote, a mano o [desde un CSV](novedades-importar.md).
5. [Revisar los recibos](recibo-revisar.md).
6. [Exportar](exportar.md) recibos y archivos.
7. [Cerrar el lote](cerrar-corregir.md).

Las liquidaciones especiales tienen su página: [vacaciones pagadas al salir](vacaciones-liquidar.md),
[SAC](sac.md), [liquidación final](liquidacion-final.md) y [Ganancias](ganancias.md).

:::{seealso}
Para practicar con datos ficticios y resultados conocidos: [Escenarios de prueba](escenarios.md).
Si algo falla: [Resolver problemas comunes](../administracion/problemas.md).
:::
