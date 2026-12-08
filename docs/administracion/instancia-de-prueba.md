# Preparar una instancia de prueba

Deja una base de Odoo con los escenarios cargados, para que una persona haga los ejercicios de
[Escenarios de prueba](../usuario/escenarios.md) sin tocar datos reales. Lo hace quien administra el servidor
de Odoo.

## Crear la base

1. Crear una base sin datos de demostración, en español (Argentina), con la zona horaria
   `America/Argentina/Cordoba` en el usuario administrador.
2. Instalar `payroll_arg` y `payroll_arg_attendance`. Se instalan también `payroll`, Ausencias y Asistencias.

   ```bash
   .venv/bin/python odoo-bin -d nomina_pruebas -i payroll_arg,payroll_arg_attendance --without-demo=all --stop-after-init
   ```

3. En **Ajustes ‣ Compañías**, cargar nombre, domicilio, CUIT y datos del último pago del F.931. Sin CUIT el
   recibo PDF y los archivos salen con datos de relleno ([E4](../revision.md#e4)).

## Cargar los escenarios

```bash
.venv/bin/python odoo-bin shell -d nomina_pruebas --no-http <<< "from odoo.addons.payroll_arg.tools.escenarios import cargar; cargar(env); env.cr.commit()"
```

El comando carga y deja listo:

- los parámetros de la compañía con los que se calcularon los resultados esperados: alícuotas, tope 4.250.000,
  detracción 7.003,68, coeficientes 0,10 y 0,15, ART 5,82% y seguros;
- la zona horaria de Córdoba en los dos calendarios del módulo;
- el feriado del 17/08/2026 en el calendario de jornalizados;
- los seis empleados ficticios (legajos 9101 a 9106) con su contrato;
- las vacaciones aprobadas de C (07 al 20/09) y de D (21 al 25/09);
- el F.572 de E aplicado a su ficha;
- el historial de Ganancias de E de enero a julio.

Si se corre dos veces, avisa y no duplica.

## Crear el usuario de quien prueba

Crear un usuario interno con estos permisos:

| Aplicación | Permiso |
|---|---|
| Haberes | Administrador. El oficial no puede usar lotes |
| Empleados | Administrador. Lo da Haberes |
| Ausencias | Administrador, para aprobar licencias |
| Asistencias | Administrador, si va a probar fichadas |

Para comprobar los permisos de los demás perfiles, ver [Dar permisos a los usuarios](usuarios.md).

## Guardar una copia limpia

1. Antes de entregar la base, duplicarla desde el gestor de bases de datos con el nombre
   `nomina_pruebas_limpia`.
2. Para volver a empezar, borrar `nomina_pruebas` y duplicar la limpia con ese nombre.

## Ver la solución

Para comparar con lo que hizo quien prueba, correr en otra base preparada igual:

```bash
.venv/bin/python odoo-bin shell -d nomina_solucion --no-http <<< "from odoo.addons.payroll_arg.tools.escenarios import cargar, ejecutar; cargar(env); ejecutar(env); env.cr.commit()"
```

Crea y calcula los ocho lotes de los ejercicios. Los importes son los de
[Resultados esperados](../usuario/resultados.md).

## Después de actualizar el módulo

Si un cambio modifica cálculos, `docs/usuario/resultados.md` cambia en el mismo cambio. Actualizar el módulo en
la instancia (ver [Instalar y actualizar](actualizar.md)) y recalcular los lotes: deberían dar los importes
nuevos.
