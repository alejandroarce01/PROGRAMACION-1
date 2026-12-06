# metodo 1

Nombre = input("Cual es tu nombre: ")
edad=(input("Cual es tu edad: "))

while not edad.isdigit():
    edad=input("Solo se perminten numeros, ingresa tu edad: ")

edad= int(edad)
print (f" Tu nombre es {Nombre} y tu edad es {edad}")

### metodo 2
Nombre = input("Cual es tu nombre: ")

while True:
    try:
        edad=int((input("Cual es tu edad: ")))
        break
    except ValueError:
        print(" Solo ingresa numeros: ")

print(f"Tu edad es: {edad}")







