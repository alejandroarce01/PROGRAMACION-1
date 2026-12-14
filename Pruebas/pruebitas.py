

# prueba de for
clave = "PARANCUARITIRIMICUARO"
for Letra in clave:
    print(Letra)

# validacion de digitos

Password="Redes202683987239876498733659876345987324698572349865"
digito=0
for c in Password:
    if c.isdigit():
        digito += 1
print(f" Digitos: {digito}")

## acumulador
total=0
for n in range(1,6):
    total += n
    print(n)
print(f"total: {total}")


## entender range
total2=0
for n in range(1,7):
    if n==2: continue
    print(n)
    total2 +=n

print(total2)


## entender break
total2=0
for n in range(1,7):
    if n==4: break
    print(n)
    total2 +=n

print(total2)


### else
puertos=[22,80,443,445]
for p in puertos:
    if p==25:
        print(f"puerto peligroso abierto {p}")
        break
else:
    print("Sin puertos inseguros abierto")

## enumerate

for i,p in enumerate(puertos, 1):
    print(i, "->", p)

# tabla del 7 con for

for n in range (1,11):
    total= n*7
    print (f"{n} x 7 = {total}")

# finally:
    # print("gracias!")

# try - except

try:
    numero=int(input("Ingresa un numero entero:"))
    print(f"El numero entero es: {numero}")


except ValueError as log:
    print("ESO no es un numero")
    print("este es el error:", log)

else:
    print("correcto")

finally:
    print("chao")


while True:
    try:
        edad_usuario = int(input("¿Cuántos años tienes? "))
        break # dato correcto: salimos del ciclo
    except ValueError:
        print("Escribe solo números. Intenta otra vez.")


# redondeo con decimales

try:
    T=float(input("cuento se hizo?:"))
    A=int(input("cuantos amigos son ?"))
    pago=T/A
    print("cada persona paga", round(pago,2),"dolares")

except ValueError:
    print("solo numeros")

except ZeroDivisionError:
    print("no dividad para cero")


## Registro de Nota
#

# try:
    # nota=float(input("ingrese la nota del estudiante"))

#pedir edad hasta que sea valida

while True:
    try:   
        edad_usuario=int(input("cuantos años tienes?"))
        if edad_usuario<0 or edad_usuario >120:
            print("esa edad no es real, escribe un vlaor entre 0 y 120")
        else: 
            break #el dato es correcto salgo del ciclo
    except ValueError:
        print("escribe solo numeros enteros, intente otra vez")

    print("Gracias, estas registrado", edad_usuario, "años")