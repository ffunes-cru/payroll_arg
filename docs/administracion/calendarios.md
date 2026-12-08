# Cargar calendarios y feriados

Deja listos los horarios de trabajo y los feriados del año, de los que salen las horas normales y los feriados
de cada recibo. Lo hace quien tiene el permiso Haberes: Administrador.

## Revisar los calendarios

El módulo trae dos calendarios:

| Calendario | Quién lo usa | Horario |
|---|---|---|
| **Jornal Fábrica UOM (44 hs/semana)** | Jornalizados | Lunes a jueves 9 horas, viernes 8 horas |
| **Administración / Mensual (40 hs/semana)** | Mensualizados | 40 horas semanales |

1. Entrar a **Haberes ‣ Nómina Argentina ‣ Horarios y Reglas de Horas Extras**.
2. Abrir cada calendario y poner la zona horaria en `America/Argentina/Cordoba`.

:::{important}
Sin la zona horaria de Argentina, un feriado puede contarse dos días ([C24](../revision.md#c24)).
:::

## Cargar los feriados del año

1. Abrir el calendario y la parte de ausencias globales.
2. Agregar un renglón por feriado, de día completo y sin recurso.
3. Repetir en el otro calendario.

Solo cuentan los feriados que caen de lunes a viernes.
