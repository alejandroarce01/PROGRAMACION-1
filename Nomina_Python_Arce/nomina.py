
##================================
# Rol de pagos - Programacion 1 #
# recibe los datos del trabajor
#valida su cedula, calcula ingresos, descuentos y muestra
#un recibo con el sueldo neto a pagar.

print("=" * 40)
print("       SISTEMA DE ROL DE PAGOS - EVOLUTION")
print("=" * 40)

#-----------------
# 1. Ingreso de datos basicos
#-----------------

nombre_empleado = input("Nombre del empleado: ").strip()
while nombre_empleado == "":
    nombre_empleado = input("El nombre no puede estar vacio. Nombre del empleado: ").strip()

numero_cedula = input("Número de cédula: ").strip()

#-----------------
#2 Validacion de la cedula 
#-----------------

cedula_valida = False
motivo_error=""

#Regla1: exactamente 10 caracteres y todos deben ser numeros

if len(numero_cedula) !=10 or not numero_cedula.isdigit():
    motivo_error= "La cédula debe tener exactamente 10 digitos numéricos"

else:

#regla2: Digitos de provincias entre 01 y 24 o 30 para el exterior
    provincia = int(numero_cedula[0:2])
    tercer_digito = int(numero_cedula[2])

    if not ((provincia >=1 and provincia <= 24) or provincia == 30):
        motivo_error = "El codigo de provicia no corresponde"

# regla3: el tercer digito debe ser menor que 6
    elif tercer_digito >= 6:
        motivo_error = " El tercer digito no corresponde"

    else: 

# regla 4 y 5 para la validacion: multiplicar los primero2 9 digitos por 2,1,2,1,2,1,2,1,2
# sin el resultado es mayor que 9 se resta 9 y luego se suma todo

        suma_digitos = 0
        for posicion in range(9):
            digito = int(numero_cedula[posicion])
            if posicion % 2 == 0:
                coeficiente = 2
            else:
                coeficiente = 1
            producto = digito * coeficiente
            if producto > 9:
                producto = producto - 9
            suma_digitos = suma_digitos + producto

# regla 6: residuo de la suma para 10 y digito verificador

        residuo = suma_digitos % 10
        if residuo == 0:
            digito_verificador= 0
        else:
            digito_verificador = 10 - residuo

#regla 7: debe ser igual al decimo digito


        if digito_verificador == int(numero_cedula[9]):
            cedula_valida = True
        else:
            motivo_error = "El digito verificador no coincide: La cedula no es valida"

# Si la cedula no es valida, se muestra el mensaje y no se calcula la nomina

if not cedula_valida:
    print()
    print("Error:", motivo_error)
    print("No se puede continuar con el cáclculo del rol de pagos.")
else:
    print("Cédula válida.")
    print()

     
    # --------------------------------------------------------
    # 3. INGRESO DE DATOS NUMÉRICOS (con try/except y validaciones)
    # --------------------------------------------------------
    cargo = input("Cargo: ").strip()
    while cargo == "":
        cargo = input("El cargo no puede estar vacío. Cargo: ").strip()
 
    # Sueldo base: float, debe ser mayor que 0
    while True:
        try:
            sueldo_base = float(input("Sueldo base mensual (USD): "))
            if sueldo_base > 0:
                break
            print("Error: el sueldo base debe ser mayor que 0.")
        except ValueError:
            print("Error: escriba solo números (ejemplo: 650.50).")
 
    # Horas extra: int, entre 0 y 60 en el mes
    while True:
        try:
            horas_extra = int(input("Horas extra trabajadas en el mes: "))
            if horas_extra >= 0 and horas_extra <= 60:
                break
            print("Error: las horas extra deben estar entre 0 y 60.")
        except ValueError:
            print("Error: escriba un número entero (ejemplo: 10).")
 
    # Bono adicional: float, puede ser 0 (no puede ser negativo)
    while True:
        try:
            bono = float(input("Bono adicional (USD, puede ser 0): "))
            if bono >= 0:
                break
            print("Error: el bono no puede ser negativo.")
        except ValueError:
            print("Error: escriba solo números (ejemplo: 50 o 0).")
    
    # Diás de falta en el mes enter 0 y 30
    while True:
        try:
            dias_falta = int(input("Días de falta en el mes de 0 a 30): "))
            if dias_falta >= 0 and dias_falta <=30:
                break
            print("Error: los días de falta deben estar entre 0 y 30.")
        except ValueError:
            print("Error: escriba un numero entero (ejemplo: 2).")
 
    # --------------------------------------------------------
    # 4. CÁLCULO DE INGRESOS
    # --------------------------------------------------------
    valor_hora = sueldo_base / 240
    pago_horas_extra = horas_extra * valor_hora * 1.5      # recargo del 50 %
    total_ingresos = sueldo_base + pago_horas_extra + bono
 
    # Anticipos: se piden aquí porque no pueden superar el total de ingresos
    while True:
        try:
            anticipos = float(input("Anticipos o préstamos a descontar (USD): "))
            if anticipos < 0:
                print("Error: los anticipos no pueden ser negativos.")
            elif anticipos > total_ingresos:
                print(f"Error: los anticipos no pueden superar el total de ingresos (${total_ingresos:.2f}).")
            else:
                break
        except ValueError:
            print("Error: escriba solo números (ejemplo: 100 o 0).")
 
    # --------------------------------------------------------
    # 5. CÁLCULO DE DESCUENTOS Y SUELDO NETO
    # --------------------------------------------------------
    aporte_iess = total_ingresos * 0.0945 # aporte personal 9,45 %
    valor_dia = sueldo_base / 30
    descuento_faltas = dias_falta * valor_dia
    total_descuentos = aporte_iess + anticipos + descuento_faltas
    sueldo_neto = total_ingresos - total_descuentos
 
    # --------------------------------------------------------
    # 6. CLASIFICACIÓN DEL EMPLEADO SEGÚN SU SUELDO NETO
    # --------------------------------------------------------
    if sueldo_neto < 500:
        rango = "Rango bajo"
    elif sueldo_neto <= 1000:
        rango = "Rango medio"
    else:
        rango = "Rango alto"
 
    # --------------------------------------------------------
    # 7. SALIDA: RECIBO DE PAGO
    # --------------------------------------------------------
    print()
    print("=" * 40)
    print("        RECIBO DE ROL DE PAGOS")
    print("=" * 40)
    print(f"Empleado : {nombre_empleado}")
    print(f"Cédula   : {numero_cedula}")
    print(f"Cargo    : {cargo}")
    print(f"Horas extra trabajadas: {horas_extra}")
    print("-" * 40)
    print("INGRESOS")
    print(f"Sueldo base            : $ {sueldo_base:,.2f}")
    print(f"Pago horas extra       : $ {pago_horas_extra:,.2f}")
    print(f"Bono adicional         : $ {bono:,.2f}")
    print(f"Total ingresos         : $ {total_ingresos:,.2f}")
    print("-" * 40)
    print("DESCUENTOS")
    print(f"Aporte IESS (9.45%)    : $ {aporte_iess:,.2f}")
    print(f"Anticipos/préstamos    : $ {anticipos:,.2f}")
    print(f"Descuento por faltas   : $ {descuento_faltas:,.2f}")
    print(f"Total descuentos       : $ {total_descuentos:,.2f}")
    print("=" * 40)
    print(f"Sueldo neto: $ {sueldo_neto:.2f}")
    print(f"Clasificación: {rango}")
    print("=" * 40)
 
print()
input("Presione Enter para salir...")
        
