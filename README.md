# Nómina Argentina (Odoo 19)

Liquidación de sueldos argentina sobre el módulo `payroll` de OCA:

- **Jornalizados UOM** (valor hora, quincenas) y **mensualizados**, con estructuras para Vacaciones,
  SAC y Liquidación Final.
- **Novedades** del período cargadas solas: calendario, feriados, vacaciones aprobadas y, con
  `payroll_arg_attendance`, fichadas. Se corrigen en una matriz por lote o por CSV.
- **Aportes y contribuciones** con tope imponible, detracción y coeficientes; ART y seguros de vida.
- **Ganancias 4ta categoría** por el método acumulativo, con escalas e importación del F.572 (SIRADIG).
- **Exportaciones:** recibo PDF, Libro de Sueldos Digital, F.931 (SICOSS), acreditaciones Galicia y
  Santander (librería `py_arg_reports`, submódulo `payroll_arg_reportes`).

**Autor:** Franco Funes · **Licencia:** [AGPL-3](LICENSE) ·
**Depende de:** `payroll` (OCA), `hr_holidays`, `resource`, `web_widget_x2many_2d_matrix` ·
**Complemento:** `payroll_arg_attendance` (horas desde fichadas).

> **Antes de liquidar en producción** leer la [revisión de octubre de 2026](docs/revision.md). Tiene
> problemas de gravedad alta: vacaciones pagadas dos veces, Ganancias en quincenas, indemnizaciones con
> aportes, F.931 y archivos bancarios.

## Documentación

**Sitio web:** <https://ffunes-cru.github.io/payroll_arg/> (se publica solo con cada cambio en `main`).

Leer en este orden. Los diagramas son [Mermaid](https://mermaid.js.org/): GitHub, GitLab, VS Code (con
*Markdown Preview Mermaid Support*) y el sitio web los dibujan solos.

| Documento | Para qué |
|---|---|
| [Conceptos](docs/conceptos.md) | El negocio, jornalizados vs. mensualizados, glosario y un recibo de referencia paso a paso. Empezar acá. |
| [Guía de uso](docs/usuario/guia.md) | Para quien liquida: una página por tarea (alta de empleados, quincena, novedades, revisar, exportar, cerrar, vacaciones, SAC, final, Ganancias). |
| [Escenarios de prueba](docs/usuario/escenarios.md) | Ocho ejercicios con empleados ficticios y sus [resultados esperados](docs/usuario/resultados.md) (**generados**). |
| [Administración](docs/administracion/puesta-en-marcha.md) | Para quien configura: puesta en marcha, compañía, convenios, calendarios, Ganancias, permisos, varias compañías, instancia de prueba y problemas comunes. |
| [Liquidación](docs/liquidacion.md) | Cómo se calcula cada concepto, con su norma: haberes, retenciones, contribuciones, Ganancias, SAC, vacaciones, final. |
| [Flujos](docs/flujos.md) | Tipos de lote, estados de un lote y de dónde sale cada novedad. |
| [Arquitectura](docs/arquitectura.md) | Qué hace cada archivo, cómo se calcula un recibo, decisiones de diseño y puntos de extensión. |
| [Conceptos de Odoo](docs/odoo.md) | Las piezas de Odoo y de `payroll` (OCA) que usa el módulo. |
| [Seguridad](docs/seguridad.md) | Cómo están hechos los permisos y qué necesita un modelo nuevo. |
| [Recetas](docs/recetas.md) | Agregar un concepto, una novedad o un parámetro, cambiar una fórmula y cómo documentar el código. |
| [Tests](docs/tests.md) | Cómo están hechos los tests (sintaxis, ORM, `Form`, permisos) y cómo correrlos, con enlaces a la documentación de Odoo. |
| [Operación](docs/operacion.md) | Comandos frecuentes y cómo se genera el sitio de documentación. |
| [Referencia](docs/referencia.md) | **Generada** desde Odoo: estructuras, reglas con su código, novedades, modelos, campos, permisos y quién llama a cada método. |
| [Código](https://ffunes-cru.github.io/payroll_arg/codigo/) | Una página por archivo Python, con el docstring, el código y el grafo de llamadas de cada función. Sólo en el sitio web: se genera con cada commit en `main`. |
| [Revisión](docs/revision.md) | Revisión de código y legal: errores de cálculo, exportaciones y usabilidad, con gravedad y propuesta. |
| [Decisiones](docs/decisiones.md) | Decisiones de negocio confirmadas (D1, D2…). |
| [Preguntas abiertas](docs/pendientes.md) | Lo que falta decidir con el liquidador y el estudio (P1, P2…), con ejemplo y opciones. |

## Inicio rápido

```bash
# Clonar con el submódulo de reportes
git clone --recurse-submodules <url> addons/payroll_arg

# Instalar o actualizar (y reiniciar el servidor)
.venv/bin/python odoo-bin -d <base> -u payroll_arg,payroll_arg_attendance --stop-after-init

# Tests, en una base de prueba
.venv/bin/python odoo-bin -d <base_de_prueba> -u payroll_arg,payroll_arg_attendance \
    --test-tags /payroll_arg,/payroll_arg_attendance --stop-after-init --http-port=8092
```

Después de instalar: completar los parámetros de la compañía, convenios, categorías, feriados y la
escala de Ganancias (ver [Poner en marcha el módulo](docs/administracion/puesta-en-marcha.md)).

## Licencia

Copyright © 2026 Franco Funes. Software libre bajo la [GNU Affero General Public License v3](LICENSE): se
puede usar, estudiar, modificar y redistribuir; las versiones modificadas, incluso las que se ofrecen como
servicio web, tienen que publicar su código con la misma licencia.

La librería `py_arg_reports` (submódulo `payroll_arg_reportes`) es de Artimezoft, bajo licencia MIT
(ver su `LICENSE`); la MIT es compatible con la AGPL.

