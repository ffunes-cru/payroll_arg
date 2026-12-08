# Operación: comandos y herramientas

Para quien mantiene el módulo: los comandos de todos los días y cómo se arma el sitio de documentación. Las
instrucciones para configurar y usar el módulo están en las guías:

| Tema | Dónde está |
|---|---|
| Puesta en marcha | [Poner en marcha el módulo](administracion/puesta-en-marcha.md) |
| Parámetros de la compañía | [Cargar los datos de la compañía](administracion/compania.md) |
| Importar novedades | [Importar novedades desde un CSV](usuario/novedades-importar.md) |
| Actualizar una base existente | [Instalar y actualizar](administracion/actualizar.md) |
| Problemas comunes | [Resolver problemas comunes](administracion/problemas.md) |

Los nombres técnicos de los parámetros de la compañía están en
[`models/res_company.py`](../models/res_company.py) y en la [referencia](referencia.md). El importador de
novedades es [`wizard/hr_payslip_run_input_import.py`](../wizard/hr_payslip_run_input_import.py); su archivo de
ejemplo, `data/ejemplo_carga_masiva_horas.csv`.

## Comandos frecuentes

Desde la carpeta de Odoo (`~/odoo_sv/odoo`):

```bash
# Actualizar (reiniciar el servidor antes: el botón Actualizar no recarga Python)
.venv/bin/python odoo-bin -d <base> -u payroll_arg,payroll_arg_attendance --stop-after-init

# Tests de los dos módulos, en una base de prueba
.venv/bin/python odoo-bin -d <base_de_prueba> -u payroll_arg,payroll_arg_attendance \
    --test-tags /payroll_arg,/payroll_arg_attendance --stop-after-init --http-port=8092

# Regenerar docs/referencia.md (base con el módulo actualizado y sin reglas editadas a mano)
.venv/bin/python odoo-bin shell -d <base> --no-http <<< \
    "from odoo.addons.payroll_arg.tools.documentacion import escribir; escribir(env)"

# Sitio de documentación (el mismo que publica GitHub Pages), desde addons/payroll_arg.
# Necesita Graphviz (Arch: pacman -S graphviz; Debian/Ubuntu: apt install graphviz)
uv run --no-project --with-requirements docs/requirements.txt sphinx-build -W --keep-going docs docs/_build/html
# Abrir docs/_build/html/index.html en el navegador
```

[`tests/test_documentacion.py`](../tests/test_documentacion.py) falla si falta un docstring o si
`docs/referencia.md` quedó viejo.

Sin `uv`: `pip install -r docs/requirements.txt` en un entorno virtual aparte y después el mismo `sphinx-build`.

## Sitio de documentación

El sitio (<https://ffunes-cru.github.io/payroll_arg/>) se genera con [Sphinx](https://www.sphinx-doc.org/), la
herramienta con la que Odoo arma su propia documentación. Junta estos documentos, con sus diagramas, y la
**referencia del código**: una página por archivo Python de `models/`, `wizard/`, `tools/`, `migrations/` y
`tests/`, con la firma, el docstring, el código y un **grafo de llamadas** de cada función. No necesita Odoo
instalado, porque lee el código sin importarlo. No se guarda en git: lo publica `.github/workflows/docs.yml` en
cada push a `main`.

| Archivo | Qué hace |
|---|---|
| `docs/conf.py` | Configuración del sitio. |
| `docs/index.md` | Portada y menú. Un documento nuevo de `docs/` se agrega a mano en el `toctree` que corresponda. |
| `docs/_ext/odoo_codigo.py` | Extensión propia: arma las páginas de código y los grafos. Un archivo Python nuevo aparece solo. |
| `docs/requirements.txt` | Paquetes que hacen falta para generarlo. |

La opción `-W` hace fallar la generación ante cualquier advertencia, por ejemplo un enlace roto entre
documentos. El CI la corre también en cada PR, así que el error aparece ahí.

El grafo de una función muestra a la izquierda quién la llama y a la derecha a quién llama, hasta dos niveles.
Cada caja lleva a esa función.

| En el grafo | Qué es |
|---|---|
| Caja violeta | La función que se está viendo. |
| Caja gris | Otra función del módulo. |
| Nota amarilla | Algo de Odoo que la llama sin que figure en el código Python: un botón de una vista, un campo calculado o un decorador del ORM (`depends`, `constrains`, `onchange`). |
| Línea punteada | Llamada supuesta por el nombre del método: no se pudo saber de qué modelo es el registro, pero en el módulo hay un solo método que se llama así. |

La referencia del código cubre sólo este repositorio: `payroll_arg_attendance` y el submódulo
`payroll_arg_reportes` no están incluidos.
