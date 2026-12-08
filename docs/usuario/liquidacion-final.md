# Hacer una liquidación final

Liquida el egreso de un empleado: último período, vacaciones no gozadas, SAC proporcional e indemnizaciones. Lo
hace quien tiene el permiso Haberes: Administrador.

## Antes de empezar

- Calcular aparte las indemnizaciones: el sistema no las calcula, solo las paga.
  - Antigüedad (Art. 245): mejor remuneración mensual × años, contando como año la fracción de más de 3 meses.
  - Preaviso (Art. 232): 1 mes, o 2 con más de 5 años.
  - Integración del mes (Art. 233): remuneración / 30 × días que faltan para fin de mes.

## Liquidar

1. Cargar la fecha de fin del contrato en la pestaña **Nómina** del empleado.
2. Crear un lote con **Tipo de Liquidación AFIP** en **Liquidación Final** y el período del último mes o
   quincena trabajada. Ver [Liquidar una quincena o un mes](quincena.md).
3. Generar el recibo.
4. En la pestaña **Novedades**, cargar:
   - las horas o los días trabajados del último período;
   - `VAC_NO_GOZ`: días del año según antigüedad × días trabajados del año / 365;
   - `SAC_BASE` y `SAC_DIAS`, con los días del semestre hasta el egreso;
   - `INDEM_ANTIG`, `INDEM_PREAV` e `INTEG_MES`, con los importes calculados aparte.
5. Hacer clic en **Recalcular Recibos** y [revisar el recibo](recibo-revisar.md).

:::{important}
Controlar con el estudio contable antes de pagar. Hoy el recibo:

- descuenta Obra Social y cuota sindical sobre las indemnizaciones ([C7](../revision.md#c7));
- paga aportes sobre las vacaciones no gozadas ([C22](../revision.md#c22));
- redondea a 2 decimales la proporción del SAC ([C23](../revision.md#c23)).
:::
