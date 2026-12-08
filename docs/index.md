# Nómina Argentina para Odoo 19

Liquidación de sueldos argentina sobre el módulo `payroll` de OCA: jornalizados UOM (quincenas) y
mensualizados, vacaciones, SAC, liquidación final, Ganancias 4ta categoría, recibo PDF, Libro de Sueldos
Digital, F.931 y acreditaciones bancarias. Software libre bajo
[AGPL-3](https://github.com/ffunes-cru/payroll_arg/blob/main/LICENSE).

| Si sos… | Empezá por |
|---|---|
| Quien liquida sueldos | [Guía de uso](usuario/guia.md) |
| Quien prueba el sistema | [Escenarios de prueba](usuario/escenarios.md) y sus [resultados esperados](usuario/resultados.md) |
| Quien prepara una base de prueba | [Preparar una instancia](usuario/preparar-instancia.md) |
| Quien quiere entender el cálculo | [Conceptos](conceptos.md) y [Liquidación](liquidacion.md) |
| Quien programa | [Arquitectura](arquitectura.md), [Recetas](recetas.md), la [referencia generada](referencia.md) y el [código](codigo/index.md) |

:::{warning}
**En revisión.** El módulo tiene problemas conocidos, algunos de gravedad alta: ver la
[revisión de código y legal](revision.md). Las dudas sin resolver están en
[Preguntas abiertas](pendientes.md).
:::

Código: [ffunes-cru/payroll_arg](https://github.com/ffunes-cru/payroll_arg) ·
[payroll_arg_attendance](https://github.com/ffunes-cru/payroll_arg_attendance) ·
[payroll_arg_reportes](https://github.com/ffunes-cru/payroll_arg_reportes).

```{toctree}
:hidden:
:caption: Usuario

usuario/README
usuario/guia
usuario/escenarios
usuario/resultados
usuario/preparar-instancia
```

```{toctree}
:hidden:
:caption: Funcional

conceptos
liquidacion
flujos
operacion
```

```{toctree}
:hidden:
:caption: Técnica

arquitectura
odoo
recetas
seguridad
tests
referencia
codigo/index
```

```{toctree}
:hidden:
:caption: Revisión

revision
decisiones
pendientes
```
