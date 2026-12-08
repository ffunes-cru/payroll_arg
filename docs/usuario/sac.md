# Liquidar el SAC

Paga el aguinaldo de junio o de diciembre en un lote propio. Lo hace quien tiene el permiso
Haberes: Administrador.

## Liquidar

1. Crear un lote con **Tipo de Liquidación AFIP** en **SAC (Aguinaldo)** y las fechas del semestre: del 1 de
   enero al 30 de junio, o del 1 de julio al 31 de diciembre. Ver
   [Liquidar una quincena o un mes](quincena.md).
2. Generar los recibos.
3. En la pestaña **Novedades**, cargar para cada empleado:
   - `SAC_BASE`: la mayor remuneración mensual del semestre. Para un jornalizado, la suma de las dos quincenas
     del mejor mes.
   - `SAC_DIAS`: los días trabajados, solo si no trabajó el semestre entero.
4. Hacer clic en **Recalcular Recibos**. El SAC es el 50% de la base, por días / 180 si se cargó `SAC_DIAS`.
5. [Revisar](recibo-revisar.md), [exportar](exportar.md) y [cerrar](cerrar-corregir.md).

:::{important}
Cargar siempre `SAC_BASE`. Sin ese dato el sistema usa el sueldo actual o una estimación que deja afuera
extras, premios y antigüedad ([C10](../revision.md#c10)).
:::

## Buscar el mejor mes

1. Entrar a **Haberes ‣ Liquidaciones del empleado**.
2. Filtrar por empleado y por mes.
3. Sumar el **Total Remunerativo** de los recibos de cada mes y tomar el mayor.
