# Exportar recibos y archivos

Genera los recibos en PDF y los archivos para ARCA y para el banco. Lo hace quien tiene el permiso
Haberes: Administrador.

## Antes de empezar

- Los recibos están calculados: se exportan los que están en espera o hechos.

## Exportar

1. Abrir el lote y hacer clic en **Exportar Reportes Argentina (PDF / AFIP / Banco)**. Para un solo recibo,
   abrirlo y hacer clic en **Imprimir Recibo de Sueldo**.
2. Elegir el **Tipo de Reporte**.
3. Para el recibo en PDF, elegir el **Diseño del Recibo**.
   **Layout 4 - Con Contribuciones Patronales** muestra base y contribuciones.
4. Hacer clic en **Generar Reporte** y descargar el archivo.

## Qué cuidar en cada archivo

| Tipo de reporte | Para qué | Cuidado |
|---|---|---|
| **Recibos de Sueldo (PDF)** | Entregar y firmar | Revisar nombre y datos del empleador ([E4](../revision.md#e4)). |
| **Libro de Sueldos Digital (AFIP LSD TXT)** | Subir a ARCA | Un archivo por lote. Los conceptos sin código LSD, como premios y presentismo, serán rechazados ([E2](../revision.md#e2)). |
| **Declaración Jurada F.931 (SICOSS TXT)** | SICOSS | No usar todavía: se arma por lote y no por mes ([E1](../revision.md#e1)). |
| **Acreditación Bancaria (Galicia Excel)** | Acreditar sueldos | Toma los recibos con neto positivo. Un empleado sin CBU sale con ceros ([E3](../revision.md#e3)). |
| **Acreditación Bancaria (Santander TXT)** | Acreditar sueldos | Igual que Galicia. |

El Libro de Sueldos Digital valida CUIL, contrato y cálculo: si falta algo, el mensaje lista los empleados.
