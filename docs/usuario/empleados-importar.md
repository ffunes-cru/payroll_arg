# Dar de alta empleados desde una planilla

Crea o actualiza muchos empleados de una vez con un archivo Excel o CSV. Lo hace quien tiene el permiso
Haberes: Administrador.

## Descargar la plantilla

1. Entrar a **Haberes ‣ Nómina Argentina ‣ Importar / Exportar Empleados**.
2. En **Operación a Realizar**, elegir **Exportar Plantilla / Empleados**.
3. En **Contenido de Exportación**, elegir **Plantilla Base Vacía (con filas de ejemplo)**.
4. Hacer clic en **Generar y Descargar Archivo Excel**.

Con **Exportar Todos los Empleados Actuales** se descarga la misma planilla con los empleados ya cargados.

## Completar la planilla

Una fila por empleado, con estas columnas: legajo, nombre, CUIL, tipo de salario, código de convenio, código de
categoría, sueldo, fecha de ingreso, código de obra social, forma de pago, CBU y lugar de trabajo.

## Importar

1. En el mismo menú, elegir **Importar Empleados desde Archivo** en **Operación a Realizar**.
2. Subir la planilla en **Archivo a Importar (Excel .xlsx o CSV)**.
3. Hacer clic en **Importar y Actualizar Empleados**.
4. Leer el **Resultado de la Operación**: muestra cuántos empleados se crearon y las filas con error.

Si el CUIL o el legajo ya existen en la compañía activa, se actualiza ese empleado. Si no, se da de alta en la
compañía activa. Un empleado de otra compañía no se toca.

:::{seealso}
[Dar de alta un empleado](empleados-alta.md): qué significa cada dato.
:::
