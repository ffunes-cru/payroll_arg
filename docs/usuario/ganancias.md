# Controlar la retención de Ganancias

La retención de Ganancias de 4ta categoría se calcula sola en cada recibo. Esta página explica qué controlar y
cómo corregirla. Lo hace quien tiene el permiso Haberes: Administrador.

## Cómo se calcula

El recibo usa el método acumulativo del año: lo ganado, menos lo descontado, menos lo deducido, contra la escala
proporcional al mes. Cada recibo deja su mes en **Haberes ‣ Nómina Argentina ‣ Ganancias: Acumuladores por
Empleado**.

Las cargas de familia y la deducción mensual salen de la ficha del empleado, que se completa al
[importar el F.572](../administracion/ganancias.md). Los recibos que se creen o recarguen después traen la
deducción en la novedad `DED_SIRADIG`.

## Empezar a mitad de año

1. Entrar a **Ganancias: Acumuladores por Empleado**.
2. Crear a mano un acumulador por cada mes anterior, con los datos del sistema viejo: bruto, aportes,
   deducciones y retención.

## Corregir la retención de un recibo

1. Abrir el recibo.
2. Cargar el importe en **Override Retención Ganancias ($)**.
3. Recalcular.

:::{important}
Revisar a mano la retención de los jornalizados:

- con dos liquidaciones en el mismo mes (dos quincenas, o SAC y mes), el acumulador queda solo con la última
  ([C2](../revision.md#c2));
- las sumas no remunerativas no se están gravando ([C3](../revision.md#c3)).
:::

:::{seealso}
[Ganancias en Liquidación](../liquidacion.md#ganancias-4ta-categoría): el cálculo paso a paso.
:::
