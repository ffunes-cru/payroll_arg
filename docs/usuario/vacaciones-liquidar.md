# Liquidar vacaciones pagadas al salir

Paga las vacaciones en un lote propio antes de que el empleado las tome, como se hace en enero y febrero. Lo
hace quien tiene el permiso Haberes: Administrador.

## Liquidar

1. [Cargar y aprobar](vacaciones-cargar.md) la licencia de vacaciones.
2. Crear un lote con **Tipo de Liquidación AFIP** en **Vacaciones** y las fechas de la licencia. Ver
   [Liquidar una quincena o un mes](quincena.md).
3. Generar los recibos. Cada uno trae los días y paga:
   - jornalizado: días × valor hora × 8,8 × 1,20;
   - mensualizado: días × sueldo / 25.
4. Calcular, [revisar](recibo-revisar.md), [exportar](exportar.md) y [cerrar](cerrar-corregir.md).

## Corregir la quincena o el mes que contiene esos días

:::{important}
La quincena o el mes que contiene los días vuelve a pagar las vacaciones ([C1](../revision.md#c1)). Además, en
jornalizados descuenta 8,8 horas por cada día corrido, incluidos sábados y domingos
([C13](../revision.md#c13)).
:::

1. En ese lote, dejar `VAC_DIAS` para que descuente las horas.
2. Poner en 0 el concepto Adelanto Vacaciones o Licencia por Vacaciones del recibo.
3. Corregir `HS_NORM` con las horas realmente trabajadas.
4. Controlar el recibo.

## Vacaciones dentro del mes, sin lote aparte

Para un mensualizado que toma vacaciones dentro del mes no hace falta otro lote: el recibo mensual paga
30 − días de básico más los días de vacaciones / 25.
