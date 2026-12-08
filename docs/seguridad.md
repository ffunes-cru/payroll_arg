# Seguridad: cómo están hechos los permisos

Los permisos combinan los grupos de `payroll` (OCA), los de Empleados de Odoo y lo que agrega este
módulo:

- grupos en menús y campos;
- reglas por departamento;
- reglas por compañía.

[`tests/test_seguridad.py`](../tests/test_seguridad.py) prueba cada perfil.

## Para quien administra

Qué permiso darle a cada persona y qué ve cada perfil: [Dar permisos a los usuarios](administracion/usuarios.md).
Qué se separa y qué se comparte entre compañías:
[Trabajar con varias compañías](administracion/varias-companias.md).

## Decisiones

- **Liquidador = Haberes: Administrador** (decisión D14 de [Decisiones](decisiones.md)): todo el circuito
  argentino trabaja con lotes, y `payroll` de OCA solo deja usar lotes al administrador. La separación entre
  liquidadores es por compañía.
- En `payroll` de OCA, cualquier permiso de Haberes da también Empleados: Administrador. Quien liquida puede
  administrar empleados. Se mantiene así (D14).
- El oficial de nómina ve recibos, novedades, líneas, acumuladores de Ganancias y F.572 solo de los empleados
  de los departamentos que dirige, de él mismo o sin departamento: son las reglas por departamento de
  [`security/payroll_arg_security.xml`](../security/payroll_arg_security.xml).
- CBU, datos de Ganancias, aporte adicional y F.572 del empleado llevan `groups` de nómina en el campo
  ([`models/hr_employee.py`](../models/hr_employee.py)): RR. HH. no los ve.
- **Estructuras salariales por compañía:** `payroll` (OCA) exige que cada estructura sea de una compañía. Cada
  compañía recibe su copia de las 8 estructuras argentinas al crearse, y al actualizar el módulo si faltan
  ([`models/res_company.py`](../models/res_company.py)).
- Reglas salariales y sus categorías, convenios, categorías laborales, tablas AFIP y calendarios del módulo
  son comunes a todas las compañías.

## Agregar un modelo con datos de nómina

Todo modelo nuevo que guarde datos de empleados o importes necesita:
1. permiso de acceso para *Haberes: Oficial* y/o *Administrador* (`security/ir.model.access.csv`);
2. regla de oficial / administrador si tiene empleado (`security/payroll_arg_security.xml`);
3. regla multi-compañía (por su compañía o la de su padre);
4. `groups="payroll.group_payroll_user"` en los campos sensibles que agregue a modelos de RR. HH.;
5. su caso en `tests/test_seguridad.py`.
