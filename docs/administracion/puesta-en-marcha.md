# Poner en marcha el módulo

Lista ordenada de lo que hay que configurar una vez, después de instalar, para poder liquidar. Lo hace un
administrador de Odoo con el permiso Haberes: Administrador.

## Antes de empezar

- El módulo está instalado. Ver [Instalar y actualizar](actualizar.md).

## Configurar

1. [Cargar los datos de la compañía](compania.md): CUIT, tipo de empresa, alícuotas, coeficientes, tope,
   detracción, ART, seguros y datos del último pago del F.931.
2. [Cargar convenios y categorías](convenios.md): cuota sindical del convenio y básico de cada categoría.
3. [Cargar calendarios y feriados](calendarios.md): zona horaria de los dos calendarios del módulo y feriados
   del año.
4. Usar el tipo de ausencia **Licencia por Vacaciones (LCT)** para las vacaciones: es el único que el recibo
   detecta.
5. [Configurar Ganancias](ganancias.md): escala vigente de ARCA e importación de los F.572.
6. [Dar permisos a los usuarios](usuarios.md). Con varias compañías, ver
   [Trabajar con varias compañías](varias-companias.md).
7. Dar de alta a los empleados, [uno por uno](../usuario/empleados-alta.md) o
   [desde una planilla](../usuario/empleados-importar.md). Cada contrato necesita tipo de salario, básico,
   estructura, calendario, convenio, categoría y códigos AFIP.

:::{important}
Antes de liquidar en producción, leer la [revisión](../revision.md): tiene problemas de gravedad alta.
:::

:::{seealso}
[Preparar una instancia de prueba](instancia-de-prueba.md), para practicar sin tocar datos reales.
:::
