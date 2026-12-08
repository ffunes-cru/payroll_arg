# Cargar vacaciones y licencias

Registra las vacaciones de un empleado para que el recibo las tome solo. Lo hace quien aprueba ausencias.

## Cargar las vacaciones

1. Entrar a **Ausencias** y crear una ausencia nueva para el empleado.
2. Elegir el tipo **Licencia por Vacaciones (LCT)**. Solo ese tipo se cuenta como vacaciones.
3. Cargar las fechas en días corridos.
4. Aprobar la ausencia. Tiene que quedar aprobada para que el recibo la cuente.

Los recibos que se generen después traen los días en la novedad `VAC_DIAS`. Si el lote ya existía, usar
**Recargar Novedades del Período** (ver [Cargar las novedades](novedades.md)).

## Otras licencias

Las licencias por enfermedad y las especiales todavía no tienen concepto propio en el recibo de jornalizados:
cargar las horas a mano en las novedades. Ver [C15](../revision.md#c15).

:::{seealso}
[Liquidar vacaciones pagadas al salir](vacaciones-liquidar.md)
:::
