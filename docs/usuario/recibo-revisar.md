# Revisar un recibo

Controla que un recibo esté bien calculado antes de exportar y cerrar. Lo hace quien tiene el permiso
Haberes: Administrador.

## Abrir y leer el recibo

1. En el lote, abrir la pestaña **Recibos**. La lista muestra antigüedad, total remunerativo y neto de cada uno.
2. Abrir el recibo con el botón de la flecha (**Abrir Recibo Completo**).
3. Mirar las líneas del cálculo: cada concepto con cantidad, base e importe.
4. Mirar el **Resumen de Liquidación Argentina**:
   - **Bases Imponibles y Topes Previsionales (Ley 24.241)**: si se aplicó el tope (**Tope Aplicado**) y la
     base del mes anterior.
   - **Antigüedad**: los años. Se pueden cambiar con **Override Antigüedad**.
   - **Ganancias 4ta Categoría**: estado e importe retenido. Se puede cambiar con
     **Override Retención Ganancias ($)**.
   - **Totales Monetarios**: remunerativo, no remunerativo, retenciones, neto, contribuciones y costo.
5. Mirar la pestaña **Contribuciones Patronales**: cada contribución con alícuota, base y total.

## Control a mano de un jornalizado

| Concepto | Cuenta |
|---|---|
| Básico | horas × valor hora |
| Feriado | horas del feriado × valor hora |
| Extras 50% y 100% | horas × valor hora × 1,5 y × 2 |
| Antigüedad | años % × (normales + feriado + extras 50% × 1,5 + extras 100% × 2) × valor hora |
| Jubilación e INSSJP | 11% y 3% del remunerativo, hasta medio tope por quincena |
| Obra Social | 3% de (remunerativo hasta medio tope + no remunerativo) |
| Cuota sindical | 2,5% de (remunerativo + no remunerativo) |
| Seguro de vida UOM | cuota fija, solo en la 2° quincena |
| Neto | remunerativo + no remunerativo − retenciones |

## Control a mano de un mensualizado

- Básico = (30 − días de vacaciones) × sueldo / 30.
- Vacaciones = días × sueldo / 25.
- Antigüedad = años % × (básico + vacaciones).

:::{note}
En una quincena las contribuciones se calculan sobre el remunerativo del mes anterior completo, así que las dos
quincenas muestran el costo del mes ([C20](../revision.md#c20)).
:::

:::{seealso}
[Liquidación](../liquidacion.md): la fórmula y la norma de cada concepto.
:::
