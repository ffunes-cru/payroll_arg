# Cargar los datos de la compañía

Carga los datos fiscales, las alícuotas y los topes que usan todas las liquidaciones de una compañía. Lo hace
un usuario con el permiso Haberes: Administrador que además tenga acceso a Ajustes.

## Cargar los datos

1. Entrar a **Ajustes ‣ Compañías**, abrir la compañía y la pestaña **Nómina Argentina (ARCA / AFIP)**.
2. En **Datos Fiscales y Previsionales**, cargar el **CUIT Empleador** (11 dígitos) y el
   **Tipo de Empresa AFIP**.
3. En **Último Pago Seguridad Social (F.931)**, cargar banco, mes, año y fecha del último F.931 pagado. Se
   imprimen en el recibo, como exige el Art. 140 inc. j de la LCT.
4. En **Contribuciones Patronales (A cargo de la Empresa)** y en
   **Retenciones Legales (A cargo del Trabajador)**, revisar los valores de la tabla de abajo.
5. Guardar.

## Qué actualizar cada mes

- El **Tope Imponible Máximo Retenciones ($)**: cambia todos los meses por movilidad. Cargar el vigente antes
  de liquidar.
- Los datos del último pago de Seguridad Social.

:::{important}
Estos valores no guardan fecha de vigencia. Si se recalcula un recibo viejo, usa el valor de hoy
([T8](../revision.md#t8)).
:::

## Valores por defecto

| Campo | Por defecto | Notas |
|---|---|---|
| **Retención Jubilación SIPA (%)** | 11% | Ley 24.241 |
| **Retención INSSJyP Ley 19.032 (%)** | 3% | Ley 19.032 |
| **Retención Obra Social Trabajador (%)** | 3% | Ley 23.660 |
| **% Jubilación Patronal SIPA** | 10,77% | Las cuatro contribuciones patronales suman 18% (Ley 27.541) |
| **Contribución Patronal INSSJyP (%)** | 1,59% | |
| **% Asignaciones Familiares Patronal AAFF** | 4,70% | |
| **% Fondo Nacional de Empleo FNE** | 0,94% | |
| **Contribución Obra Social Patronal (%)** | 6% | |
| **Coef. Contrib. Seg. Social** | 0,10 | Se copia a cada lote, donde se puede cambiar |
| **Coef. Contrib. Obra Social** | 0,15 | Se copia a cada lote, donde se puede cambiar |
| **Detracción Ley 27.541 SIPA ($)** | 7.003,68 | Mensual |
| **Tope Imponible Máximo Retenciones ($)** | 4.250.000 | Actualizar cada mes |
| **Alícuota Variable ART (%)** | 5,82% | Según póliza |
| **Cuota Fija ART ($)** | 1.300 | No se usa ([C12](../revision.md#c12)) |
| **Seguro Colectivo de Vida Obligatorio ($)** | 424,62 | Prima mensual |
| **Seguro de Vida UOM ($)** | 8.045,65 | A cargo del empleador ([C18](../revision.md#c18)) |
| **Seguro de Vida UOM Trabajador ($)** | 8.045,65 | A cargo del trabajador ([C18](../revision.md#c18)) |

:::{seealso}
[Trabajar con varias compañías](varias-companias.md): los parámetros se completan en cada una.
:::
