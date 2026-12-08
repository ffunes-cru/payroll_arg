# Nómina Argentina para Odoo 19

Liquidación de sueldos argentina sobre el módulo `payroll` de OCA: jornalizados UOM (quincenas) y
mensualizados, vacaciones, SAC, liquidación final, Ganancias 4ta categoría, recibo PDF, Libro de Sueldos
Digital, F.931 y acreditaciones bancarias. Software libre bajo
[AGPL-3](https://github.com/ffunes-cru/payroll_arg/blob/main/LICENSE).

| Para… | Empezar por |
|---|---|
| Quien liquida sueldos | [Guía de uso](usuario/guia.md) |
| Quien prueba el sistema | [Escenarios de prueba](usuario/escenarios.md) y sus [resultados esperados](usuario/resultados.md) |
| Quien configura el módulo | [Poner en marcha el módulo](administracion/puesta-en-marcha.md) |
| Quien prepara una base de prueba | [Preparar una instancia](administracion/instancia-de-prueba.md) |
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
:caption: Para empezar

conceptos
```

```{toctree}
:hidden:
:caption: Guía de uso

usuario/guia
usuario/empleados-alta
usuario/empleados-importar
usuario/vacaciones-cargar
usuario/quincena
usuario/novedades
usuario/novedades-importar
usuario/recibo-revisar
usuario/exportar
usuario/cerrar-corregir
usuario/vacaciones-liquidar
usuario/sac
usuario/liquidacion-final
usuario/ganancias
```

```{toctree}
:hidden:
:caption: Pruebas

usuario/escenarios
usuario/resultados
```

```{toctree}
:hidden:
:caption: Administración

administracion/puesta-en-marcha
administracion/actualizar
administracion/compania
administracion/convenios
administracion/calendarios
administracion/ganancias
administracion/usuarios
administracion/varias-companias
administracion/instancia-de-prueba
administracion/problemas
```

```{toctree}
:hidden:
:caption: Cálculo

liquidacion
flujos
```

```{toctree}
:hidden:
:caption: Desarrollo

arquitectura
odoo
seguridad
recetas
tests
operacion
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
