# Dar permisos a los usuarios

Define qué permiso lleva cada persona y qué ve con él. Lo hace un administrador de Odoo, en la ficha de cada
usuario.

## Elegir el permiso

| Persona | Permiso | Qué puede hacer |
|---|---|---|
| Usuario de otra área | Ninguno de Haberes | No ve la aplicación ni datos de sueldos |
| RR. HH. | Empleados: Oficial o Administrador | Fichas y contratos, con el CUIL |
| Liquidador | Haberes: Administrador | Todo lo de nómina de sus compañías |
| Oficial de nómina | Haberes: Oficial | Recibos de sus departamentos; no puede usar lotes |

El liquidador lleva siempre Haberes: Administrador: todo el circuito argentino trabaja con lotes, y solo ese
permiso deja usarlos. La separación entre liquidadores es por compañía.

:::{important}
Cualquier permiso de Haberes da también Empleados: Administrador. Quien liquida puede administrar empleados.
:::

## Qué ve cada perfil

### Usuario de otra área

- De los empleados, solo lo público.
- No ve la aplicación Haberes ni el menú Nómina Argentina.

### RR. HH.

- Ficha del empleado, con el CUIL, y contratos.
- No ve CBU, datos de Ganancias, F.572, sueldos ni recibos.

### Oficial de nómina

- La aplicación Haberes y el menú Nómina Argentina.
- En la ficha: CUIL, CBU, cargas y deducciones de Ganancias, aporte adicional, F.572 y sueldo o valor hora.
- Recibos, novedades, líneas y acumuladores de Ganancias de los empleados de los departamentos que dirige, de
  él mismo o sin departamento.
- Convenios, categorías, tablas AFIP y escalas de Ganancias, solo en lectura.
- No ve lotes, no puede usar **Actualizar Sueldos de Contratos** ni cambiar los datos de la compañía.

### Liquidador

- Todo lo anterior, de todos los empleados de sus compañías.
- Lotes.
- Convenios, categorías, tablas AFIP y escalas de Ganancias, en lectura y escritura.
- **Actualizar Sueldos de Contratos**.
- Alícuotas, tope, detracción y seguros de la compañía, solo si además tiene acceso a Ajustes.

:::{seealso}
[Trabajar con varias compañías](varias-companias.md).
[Seguridad](../seguridad.md): cómo están hechos los permisos.
:::
