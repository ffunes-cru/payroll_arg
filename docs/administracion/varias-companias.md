# Trabajar con varias compañías

Explica qué hay que repetir en cada compañía y qué se comparte, cuando una misma base liquida más de una. Lo
hace un administrador de Odoo.

## Qué queda separado

Todo dato de nómina queda en la compañía de su lote o de su empleado:

- lotes, recibos, novedades, líneas y valores del lote;
- escalas y acumuladores de Ganancias;
- F.572.

Un usuario solo ve los de las compañías que tiene habilitadas.

## Configurar cada compañía

1. [Cargar los datos de la compañía](compania.md) en cada una: alícuotas, tope, detracción, coeficientes y
   seguros son propios de cada compañía.
2. [Cargar la escala de Ganancias](ganancias.md) en cada una: el recibo usa la de su compañía. Se puede
   duplicar una escala y cambiarle la compañía.
3. Habilitar las compañías en el usuario de cada liquidador. El liquidador elige en cuál trabaja con el selector
   de compañía.

Las estructuras salariales no hay que copiarlas: cada compañía recibe su copia de las 8 estructuras argentinas
al crearse, y al actualizar el módulo si faltan. El empleado y el lote toman las de su compañía.

## Qué se comparte

Reglas salariales y sus categorías, convenios, categorías laborales, tablas AFIP y calendarios del módulo son
comunes a todas las compañías.

:::{important}
Un cambio en una regla salarial o en un convenio vale para todas las compañías.
:::
