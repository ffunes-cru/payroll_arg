# Recetas

Cambios habituales, paso a paso. Al terminar cualquier cambio de código: tests, regenerar la
[referencia](referencia.md) (comando en [Operación](operacion.md#comandos-frecuentes)), actualizar el
documento de `docs/` que corresponda y commitear todo junto.

## Cambios que no requieren programar

Se hacen desde la interfaz y están en las guías:

| Quiero… | Guía |
|---|---|
| Actualizar el tope imponible, una alícuota, la ART o un seguro | [Cargar los datos de la compañía](administracion/compania.md) |
| Cambiar los coeficientes de contribución de un lote | [Liquidar una quincena o un mes](usuario/quincena.md) |
| Nueva escala salarial del convenio | [Cargar convenios y categorías](administracion/convenios.md) |
| Nueva escala de Ganancias | [Configurar Ganancias](administracion/ganancias.md) |
| Mismo valor de una novedad para todo el lote | [Cargar las novedades](usuario/novedades.md) |
| Feriados del año | [Cargar calendarios y feriados](administracion/calendarios.md) |
| Corregir la retención de Ganancias de un recibo | [Controlar la retención de Ganancias](usuario/ganancias.md) |
| Base de contribuciones distinta para un jornalizado | [Liquidar una quincena o un mes](usuario/quincena.md) |
| Antigüedad reconocida distinta | [Revisar un recibo](usuario/recibo-revisar.md) |

## Agregar un concepto con importe (premio, adicional, descuento)

1. En `data/salary_structure_jornal_data.xml`:
   - una regla (`hr.salary.rule`) con código, secuencia, categoría (`cat_rem`, `cat_norem`, `cat_ret`)
     y **tipo de concepto** (1, 2 o 3);
   - el **código LSD** registrado en ARCA (`afip_code`, nunca "0") y la unidad;
   - condición `inp('CÓDIGO') > 0` e importe `result = inp('CÓDIGO')` (negativo si es descuento);
   - un comentario `#` con qué es y su norma.
2. Una entrada (`hr.rule.input`) con el mismo código y `input_id` a la regla.
3. Agregar la regla a las estructuras que correspondan (`rule_ids`).
4. **Secuencia.** Los haberes van antes de 100 (`GROSS`); las retenciones entre 110 y 199. Si la
   antigüedad (20) tiene que incluirlo, va antes de 20. Si Ganancias (150) lo tiene que deducir, va
   antes de 150.
5. Si es una cantidad (horas, días, unidades), sumarla a `QUANTITY_INPUT_CODES` en
   [`models/hr_payslip_run.py`](../models/hr_payslip_run.py), para que aparezca en la primera matriz.
6. Test en [`tests/test_novedades.py`](../tests/test_novedades.py).
7. Actualizar la tabla de [Liquidación](liquidacion.md) y la de
   [Cargar las novedades](usuario/novedades.md#novedades-disponibles), y regenerar la referencia.

## Agregar una novedad automática

1. Calcularla en `_get_period_input_amounts()` de [`models/hr_payslip.py`](../models/hr_payslip.py) (o en un
   módulo que lo extienda, como `payroll_arg_attendance`) y devolverla en el diccionario `{código: valor}`.
2. Se carga sola al crear el recibo y con *Recargar*. Un valor del lote tiene precedencia.
3. Documentarla en [Flujos](flujos.md#novedades).

## Agregar un parámetro para las reglas

1. Campo en `res.company` (y en el lote si se cambia por lote) con su vista.
2. Agregarlo a `hr.payslip.get_payroll_dict()`. Las reglas lo leen como `payroll.<clave>`.
3. Si es obligatorio, la regla hace `raise ValueError("Falta configurar …")`: el motor lo muestra con el
   nombre de la regla.
4. Documentarlo en [Cargar los datos de la compañía](administracion/compania.md).

## Cambiar una fórmula

1. Editar la regla en el XML, con un comentario de qué cambió y por qué.
2. Correr [`tests/test_recibos_referencia.py`](../tests/test_recibos_referencia.py). Si falla, el cambio rompe
   un recibo de referencia: confirmarlo con el liquidador antes de tocar el test.
3. Si cierra un punto de la [revisión](revision.md), quitar la marca `@bug` del código y el punto del
   documento.

## Escribir un test

Ver [Tests](tests.md): anatomía, ORM, `Form`, permisos y cómo correrlos.

## Documentar código

El código se documenta con las etiquetas de **Doxygen** (`@file`, `@param`, `@return`…), en español. Las
páginas de [código](codigo/index.md) del sitio muestran cada docstring tal cual está escrito.
[`tests/test_documentacion.py`](../tests/test_documentacion.py) falla si falta algo;
[`tools/documentacion.py`](../tools/documentacion.py) dice exactamente qué.

- **Archivo:** empieza con un docstring `@file` que dice qué contiene.
- **Clase y función:** docstring con **qué hace y por qué**, la regla de negocio y la norma (artículo de
  la LCT, ley, CCT). Las unidades de los importes (pesos, horas, días).
- **Parámetros:** `@param` por cada uno; `@return` si devuelve algo; `@throws` para los errores que ve el
  usuario.
- **Problemas conocidos:** `@bug <id>` con el id de [revisión](revision.md). Se listan con `grep -rn "@bug" models wizard`.
- **Constantes de módulo:** comentario `##` arriba.
- **Reglas salariales** (XML): comentario `#` al principio del código Python con el concepto, la norma
  y los ids de la revisión que la afectan.

Un ejemplo completo, con constante, docstring, `@return` y `@bug`: `QUINCENA_TYPES` y
`_get_tope_imponible()` en [`models/hr_payslip.py`](../models/hr_payslip.py).

## Actualizar la documentación

| Cambió… | Actualizar |
|---|---|
| Un modelo, campo, permiso, regla, estructura o método público | Regenerar `docs/referencia.md`. |
| Una fórmula o un concepto | `docs/liquidacion.md`. |
| Un tipo de lote, una novedad automática o un paso del proceso | `docs/flujos.md`. |
| Un parámetro o un menú | La guía de `docs/administracion/` o `docs/usuario/` que lo nombre. |
| Un comando o una herramienta | `docs/operacion.md`. |
| Se resolvió o apareció un problema | `docs/revision.md` y la marca `@bug`. |
| Se respondió una pregunta | Pasarla de `docs/pendientes.md` a `docs/decisiones.md`. |
| Un importe de los escenarios o un paso que ve el usuario | Regenerar `docs/usuario/resultados.md` y actualizar `docs/usuario/escenarios.md` y la guía de `docs/usuario/` de ese paso. |
