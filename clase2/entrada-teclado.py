
# ingreso por teclado
# trabajo autonomo- revisar com evitar si el usuario ingresa texto
#no se caiga o de error

nombre = input("Cual es su nombre:").strip().upper()
edad = int(input("Ingrese su edad:"))
precio = float(input("ingrese el Precio"))


print( "Hola", nombre)

# cadena formateada
print(f"Hola {nombre}, tienes {edad} años")
print("Logitud de nombre", len(nombre))
if edad >= 18 : 
        print("Mayor de edad")
else: 
    print("Menor de edad")

#for i in range(5):
#   print(i)

for i in range(1,5):
    print(i)


frutas = ["manzana", "fresa", "pera"]

for fruta in frutas :
     print(fruta)


#aumeto de 2 en 2

for i in range(0,11,2): 
    print(i)   

# i=0  esto genera un ciclo infinito
#while i < 5:
#   print(i)
#

i=0
while i<5:
    print(i)
    i=i+1
    