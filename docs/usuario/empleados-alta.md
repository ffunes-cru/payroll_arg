# Dar de alta un empleado

Deja a un empleado listo para liquidar: contrato, convenio, categoría, datos de pago y códigos de AFIP. Lo hace
quien tiene el permiso Haberes: Administrador.

## Antes de empezar

- El [convenio y la categoría](../administracion/convenios.md) del empleado tienen que estar cargados.
- Tener a mano CUIL, legajo, fecha de ingreso, obra social y CBU.

## Cargar los datos de nómina

1. Entrar a **Empleados** y crear un empleado nuevo. Escribir el nombre.
2. Abrir la pestaña **Nómina**. Todo lo de la liquidación está en esa pestaña.
3. En el bloque del contrato, arriba a la izquierda, cargar la **Fecha de inicio del contrato**. Es la fecha de
   ingreso y de ella sale la antigüedad. La fecha de fin queda vacía salvo en un egreso.
4. En **Convenio**, a la derecha:
   - Marcar **Convencionado** si está en convenio (cuota sindical y antigüedad). Sin marcar queda fuera de
     convenio.
   - Elegir el **Convenio Colectivo**, por ejemplo UOM.
   - Elegir la **Categoría Profesional**. Completa sola el tipo de salario, el sueldo o valor hora, la
     estructura salarial y el horario.
5. Revisar, a la izquierda, lo que completó la categoría:
   - **Tipo de Salario**: en un jornalizado el importe es el valor hora; en un mensualizado, el sueldo mensual.
     Al cambiarlo se ajustan solos la estructura, el horario y la periodicidad.
   - **Sueldo / Valor hora**: el de la categoría. Cambiarlo si se pactó otro.
   - **Estructura salarial** y **Horas laborables**: las del tipo de salario. No hace falta tocarlas.
6. En **Identificación**, cargar **CUIL** (se valida), **N° de Legajo**, **Obra Social (RNOS)**,
   **Adherentes Obra Social** y **Lugar de Trabajo**.
7. En **Pago**, elegir la **Forma de Pago** y cargar el **CBU Bancario** (22 dígitos).
8. En **Datos AFIP (F.931 y Libro de Sueldos)**, completar modalidad de contratación, situación de revista,
   condición, actividad, zona y código de siniestrado. Van al F.931 y al Libro de Sueldos.
9. En **Contribuciones especiales**, completar solo lo que corresponda: seguro de vida obligatorio, reducción,
   aporte adicional, tarea diferencial.
10. Guardar.

:::{important}
Sin fecha de inicio el empleado no tiene contrato y no se puede liquidar. Al generar un lote aparece el aviso
"Estos empleados no tienen contrato vigente…".
:::

Los datos de Ganancias (cónyuge, hijos e hijos incapacitados), al pie de la pestaña, se completan solos con el
F.572. Ver [Ganancias](ganancias.md).

Los campos de Odoo de tipo de contrato y tipo de estructura salarial no se usan y no aparecen.

## Dar de baja

1. Cargar la fecha de fin del contrato en la pestaña **Nómina**.
2. Hacer la [liquidación final](liquidacion-final.md).

:::{seealso}
[Dar de alta empleados desde una planilla](empleados-importar.md)
:::
