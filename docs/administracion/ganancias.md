# Configurar Ganancias

Carga la escala del impuesto y las declaraciones F.572 de los empleados, que el recibo necesita para retener
Ganancias de 4ta categoría. Lo hace quien tiene el permiso Haberes: Administrador.

## Cargar la escala

Se hace cada vez que ARCA publica una escala nueva. Sin escala vigente para la fecha del recibo, no se retiene.

1. Entrar a **Haberes ‣ Nómina Argentina ‣ Ganancias: Escalas y Deducciones Art. 94**.
2. Duplicar la escala anterior o crear una nueva.
3. En **Vigencia**, cargar las fechas del período.
4. En **Deducciones Personales Anuales (Art. 30 LIG)**, cargar los importes anuales que publica ARCA.
5. En **Tramos de la Escala Progresiva (Art. 94)**, cargar los tramos.

:::{important}
La escala 2026 que trae el módulo es de ejemplo. Reemplazarla por la oficial antes de retener
([C5](../revision.md#c5)).
:::

## Importar los F.572

1. Descargar del servicio "SIRADIG - Empleador" de ARCA el ZIP con las presentaciones, o un XML individual.
2. Entrar a **Haberes ‣ Nómina Argentina ‣ Importar SIRADIG AFIP (XML / ZIP)**.
3. Subir el archivo y elegir el **Año Fiscal de Referencia**.
4. Dejar marcado **Aplicar inmediatamente a la Ficha del Empleado**.
5. Hacer clic en **Procesar e Importar F.572**. Cada declaración se empareja con el empleado por su CUIL.

La importación actualiza en cada ficha el cónyuge, los hijos y la deducción mensual.

## Aplicar una declaración más tarde

1. Entrar a **Haberes ‣ Nómina Argentina ‣ Ganancias: Declaraciones SIRADIG (F.572)**.
2. Abrir la declaración y hacer clic en **Aplicar a la Ficha del Empleado**.

En la pestaña **Nómina** del empleado, **Recargar desde Último F.572** vuelve a copiar a la ficha las
deducciones de la última declaración importada.

:::{important}
Con la aplicación inmediata, importar una presentación vieja después de una nueva deja en la ficha los datos de
la vieja ([T9](../revision.md#t9)).
:::

:::{seealso}
[Controlar la retención de Ganancias](../usuario/ganancias.md)
:::
