# Instalar y actualizar

Instala el módulo en una base y lo actualiza cuando cambia el código. Lo hace quien administra el servidor de
Odoo.

## Instalar

1. Clonar el repositorio con su submódulo de reportes. Sin el submódulo el módulo no carga.

   ```bash
   git clone --recurse-submodules <url> addons/payroll_arg
   ```

2. Instalar `payroll_arg` y, si se usan fichadas, `payroll_arg_attendance`.
3. Seguir con [Poner en marcha el módulo](puesta-en-marcha.md).

## Actualizar

1. Reiniciar el servidor: el botón de actualizar de Odoo no recarga el código.
2. Actualizar los dos módulos desde la carpeta de Odoo:

   ```bash
   .venv/bin/python odoo-bin -d <base> -u payroll_arg,payroll_arg_attendance --stop-after-init
   ```

## Qué cambia al actualizar

- Las reglas y las estructuras salariales se reescriben en cada actualización. Un cambio hecho a mano en una
  regla desde la interfaz se pierde: los cambios van en el código.
- La escala de Ganancias y los datos de ejemplo no se pisan.
- La versión 19.0.2.0.0 borra los campos de novedades del recibo y del lote, sin migrar sus valores, y limpia las
  asistencias duplicadas de los calendarios.

:::{seealso}
[Comandos frecuentes](../operacion.md#comandos-frecuentes), para tests y documentación.
:::
