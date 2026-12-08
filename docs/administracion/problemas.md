# Resolver problemas comunes

Qué hacer ante los avisos y los resultados inesperados más habituales al liquidar. Para quien liquida y para
quien administra el módulo.

## "Estos empleados no tienen contrato vigente entre…"

Aparece al generar los recibos. Al calcular, el aviso dice "no tiene contrato vigente en el período". Al
empleado le falta la fecha de inicio del contrato, empieza después del período o su fecha de fin es anterior.

1. Entrar a **Empleados** y abrir el empleado.
2. En la pestaña **Nómina**, cargar la **Fecha de inicio del contrato**, que es la de ingreso. Borrar la fecha de
   fin si no corresponde.
3. Guardar.
4. Volver al lote y hacer clic en **Generar Recibos** otra vez, o en **Recalcular Recibos**.

## "tiene salario básico $0"

El contrato no tiene básico. Cargar el sueldo o el valor hora en la pestaña **Nómina** del empleado, o elegir la
categoría.

## "Falta configurar la alícuota…" o "Coeficiente de contribución inválido"

Un parámetro de la compañía o del lote está en 0. Completarlo en
[los datos de la compañía](compania.md) o en el lote.

## Las tablas de novedades no muestran un empleado o una columna

El recibo no tiene esa novedad. Hacer clic en **Recargar Novedades del Período**: agrega las que falten.

## Horas o feriados de otro período

Se cambiaron las fechas del lote ([T3](../revision.md#t3)). Hacer clic en
**Recargar Novedades del Período**.

## Vacaciones pagadas dos veces

Hay un lote de Vacaciones y además una quincena o un mes con esos días ([C1](../revision.md#c1)). Seguir
[Liquidar vacaciones pagadas al salir](../usuario/vacaciones-liquidar.md).

## Ganancias en 0

No hay escala vigente para la fecha, o el empleado no alcanza a tributar. Revisar la
[escala de Ganancias](ganancias.md) y el acumulador del empleado.

## El recibo PDF o el Libro de Sueldos Digital falla

Faltan datos (CUIL, contrato) o el recibo está sin calcular. El mensaje lista los empleados.

## `ModuleNotFoundError: py_arg_reports`

Falta el submódulo de reportes. Lo resuelve quien administra el servidor, en la carpeta del módulo:

```bash
git submodule update --init
```
