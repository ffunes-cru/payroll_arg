# Importar novedades desde un CSV

Carga de una vez las novedades de muchos empleados en un lote. Lo hace quien tiene el permiso
Haberes: Administrador.

## Antes de empezar

- El lote está en borrador y cada empleado del archivo tiene un recibo editable en él.
- El archivo es un CSV en UTF-8 o Latin-1, con separador `;` o `,`. Los decimales van con coma o con punto.

## Armar el archivo

Una fila por empleado. Las columnas `legajo`, `cuil` y `nombre` identifican al empleado: se busca primero por
legajo, después por CUIL y después por nombre. Cada columna restante lleva como encabezado el código de una
[novedad](novedades.md#novedades-disponibles).

```text
legajo;HS_NORM;HS_EXT50;HS_EXT100;VAC_DIAS;CANT_VIANDAS
1001;88;10;4;0;10
```

Una celda vacía no modifica el valor que ya tiene el recibo. También se aceptan los encabezados históricos
`hs_norm`, `horas_normales`, `vac_dias` y `vacaciones`, entre otros.

## Importar

1. Abrir el lote y hacer clic en **Importar Novedades (CSV)**.
2. Subir el archivo en **Archivo CSV** y hacer clic en **Importar**.
3. Leer el aviso: dice a cuántos empleados se les cargaron novedades y cuáles no tienen recibo en el lote.
4. Hacer clic en **Recalcular Recibos**.

:::{important}
Una columna con un código mal escrito se guarda sin aviso y ninguna regla la lee. Revisar los encabezados y
controlar en las tablas del lote que los valores hayan entrado ([U1](../revision.md#u1)).
:::
