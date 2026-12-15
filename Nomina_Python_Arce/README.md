# Sistema de Rol de Pagos en Python

Programa de consola para calcular el rol de pagos mensual de un empleado.
Proyecto de la asignatura **Programación I** — Universidad Ecotec.

## ¿Qué hace?

1. Solicita los datos del empleado: nombre, cédula, cargo, sueldo base, horas extra, bono y anticipos.
2. Valida que la **cédula ecuatoriana** sea correcta (provincia, tercer dígito y dígito verificador). Si no lo es, muestra el motivo y no continúa.
3. Calcula los ingresos y descuentos.
4. Muestra un **recibo** con el sueldo neto y clasifica al empleado según su rango.

## Cálculos

| Concepto | Fórmula |
|---|---|
| Valor de la hora | sueldo base / 240 |
| Pago de horas extra | horas extra × valor de la hora × 1,5 |
| Total de ingresos | sueldo base + horas extra + bono |
| Aporte personal al IESS | total de ingresos × 9,45 % |
| Total de descuentos | aporte al IESS + anticipos |
| Sueldo neto | total de ingresos − total de descuentos |

**Clasificación según el sueldo neto:** menos de $500 = rango bajo, de $500 a $1000 = rango medio, más de $1000 = rango alto.

## Validaciones

- La cédula debe tener 10 dígitos numéricos, provincia entre 01 y 24 (o 30), tercer dígito menor que 6 y dígito verificador correcto.
- El sueldo base debe ser mayor que 0.
- Las horas extra deben estar entre 0 y 60.
- Los anticipos no pueden ser mayores que el total de ingresos.
- Si se escriben letras donde se espera un número, el programa muestra un mensaje y vuelve a preguntar (`try/except`), sin cerrarse.

## Cómo ejecutarlo

Requiere [Python 3](https://www.python.org/downloads/).

```bash
python nomina.py
```

También puede abrirse el ejecutable `nomina.exe` en Windows.

## Mejoras de los colaboradores

| Colaborador | Usuario de GitHub | Mejora realizada | Commit |
|---|---|---|---|
| Hugo Quinteros | hugovin89net | Se agrega el calculo de descuento por faltas en días laborales.| https://github.com/alejandroarce01/Nomina_Arce/commit/dc3290119d83d39fb176987606e67d02daffb599 |
| | | | |
| | | | |


## Autor

Manuel Arce R. — Docente: Gregorio Cruz — 13/12/2026
