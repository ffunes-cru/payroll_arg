# Liquidar una quincena o un mes

Arma el lote de un período, genera un recibo por empleado y lo deja calculado. Lo hace quien tiene el permiso
Haberes: Administrador.

## Antes de empezar

- Los empleados tienen contrato vigente en el período. Ver [Dar de alta un empleado](empleados-alta.md).
- El [tope imponible y los datos de la compañía](../administracion/compania.md) están al día.
- Las vacaciones del período están [cargadas y aprobadas](vacaciones-cargar.md).

## Crear el lote

1. Entrar a **Haberes ‣ Procesamiento de liquidaciones** y crear un lote nuevo.
2. Escribir el nombre, por ejemplo "1° Quincena Agosto 2026".
3. Elegir el período en el selector de fechas: hacer clic en el primer día y después en el último.
4. En **Parámetros de Liquidación AFIP / ARCA**, completar:
   - **Tipo de Liquidación AFIP**: **1° Quincena** (del 1 al 15) o **2° Quincena** (del 16 al último día)
     para jornalizados, **Mensual** para mensualizados. Propone el número de liquidación y la estructura.
   - **Fecha de Pago**. Por defecto, el fin del período.
   - **Coef. Contrib. Seg. Social** y **Coef. Contrib. Obra Social**: vienen de la compañía y se pueden cambiar
     para este lote.
5. Guardar.

## Generar los recibos

1. Hacer clic en **Generar Recibos**, elegir los empleados y hacer clic en **Generar**.
2. Si algún empleado no tiene contrato en el período, el sistema lo nombra y no genera nada. Cargarle la fecha
   de inicio del contrato o sacarlo de la selección.

Cada recibo nace calculado, en estado **En espera**, con sus novedades automáticas: horas normales (88 por
quincena, o las fichadas), feriados del período, días de vacaciones aprobadas y deducción del SIRADIG. En la
2° quincena y en el mes se suma el aporte adicional de Seguridad Social.

## Completar y calcular

1. [Cargar las novedades](novedades.md) del lote y de cada empleado en la pestaña **Novedades**.
2. Si es el primer mes en Odoo, abrir cada recibo desde la pestaña **Recibos** y cargar en
   **Bruto Mes Anterior Manual ($)** el bruto remunerativo del mes anterior del sistema viejo. La quincena toma
   de ahí la base de contribuciones. Se puede editar mientras el recibo está en borrador o en espera.
3. Hacer clic en **Recalcular Recibos**. Si falta contrato, estructura o básico, el sistema avisa con el nombre
   del empleado.
4. [Revisar los recibos](recibo-revisar.md), [exportar](exportar.md) y [cerrar el lote](cerrar-corregir.md).

:::{important}
Si se cambian las fechas del lote, hacer clic en **Recargar Novedades del Período**. Si no, quedan las horas y
los feriados del período anterior ([T3](../revision.md#t3)).
:::

:::{seealso}
[Tipos de lote y sus novedades automáticas](../flujos.md#el-mes-de-un-liquidador)
:::
