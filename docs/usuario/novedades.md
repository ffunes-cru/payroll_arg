# Cargar las novedades

Carga en un lote los datos variables del período: horas, días, premios, viandas. Lo hace quien tiene el permiso
Haberes: Administrador, mientras el lote está en borrador.

## Cargar un valor igual para todos

Sirve para lo que no cambia de un empleado a otro, por ejemplo el precio de la vianda.

1. Abrir el lote y la pestaña **Novedades**.
2. En **Valores del Lote**, agregar un renglón: elegir la **Novedad** y escribir el **Valor**.
3. Hacer clic en **Aplicar a todos**. El valor se escribe en todos los recibos editables del lote.

## Cargar los valores de cada empleado

1. En la misma pestaña, usar las dos tablas: **Horas, Días y Cantidades por Empleado** e
   **Importes por Empleado ($)**. Hay una fila por empleado y una columna por novedad.
2. Escribir el valor en la celda. Una celda vacía o en 0 hace que el concepto no aparezca en el recibo.
3. Hacer clic en **Recalcular Recibos**.

Para muchos empleados conviene [importar las novedades desde un CSV](novedades-importar.md).

## Volver a leer las novedades automáticas

**Recargar Novedades del Período**, en el lote o en un recibo, vuelve a leer calendario, licencias, fichadas y
ficha del empleado. Agrega también las celdas que falten en las tablas.

:::{important}
La recarga vuelve a escribir horas, feriados, vacaciones, SIRADIG y aporte adicional aunque se hayan corregido a
mano. Usarla antes de corregir, no después ([U3](../revision.md#u3)). Los códigos fijados en
**Valores del Lote** no se pisan.
:::

## Novedades disponibles

| Código | Qué es | Se carga sola |
|---|---|---|
| `HS_NORM` | Horas normales trabajadas | Sí: 88 por quincena menos vacaciones, o las fichadas |
| `HS_EXT50`, `HS_EXT100` | Horas extras al 50% y al 100% | Con fichadas |
| `FERIADO` | Horas de feriado pagas | Sí: feriados de lunes a viernes × 8,8 |
| `VAC_DIAS` | Días corridos de vacaciones gozadas | Sí: licencias aprobadas |
| `PRESENTISMO`, `PREMIO_PROD`, `OBJETIVOS`, `PORTITULO` | Adicionales remunerativos, en pesos | No |
| `ASIG_NO_REM`, `GRATIF_NO_REM`, `COMPENS_NO_REM` | Sumas no remunerativas, en pesos | No |
| `CANT_VIANDAS`, `PRECIO_VIANDA` | Descuento de comedor: unidades y precio | No. El precio va como valor del lote |
| `APORTE_ADIC_SS` | Aporte adicional de Seguridad Social, en pesos | Sí: ficha, en 2° quincena y mensual |
| `DED_SIRADIG` | Deducción mensual de Ganancias (F.572), en pesos | Sí: ficha |
| `SAC_BASE`, `SAC_DIAS` | Mejor sueldo del semestre y días trabajados | No |
| `VAC_NO_GOZ` | Días de vacaciones no gozadas al egreso | No |
| `INDEM_ANTIG`, `INDEM_PREAV`, `INTEG_MES` | Indemnizaciones del despido, en pesos | No |

:::{important}
El feriado automático vale 8,8 horas, el promedio. De lunes a jueves son 9 horas: corregir `FERIADO` a mano
([C14](../revision.md#c14)).
:::

:::{seealso}
[De dónde sale el valor de cada novedad](../flujos.md#novedades)
:::
