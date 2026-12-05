#simulacion de puertos

puertos=[22,80,443,21,3389,8080]

# recorrer toda la lista de puertos
print("*** lista de puertos ***")
for puerto in puertos:
    print("revisando puerto", puerto)


print ("**** Casificar los puertos ***")

for puerto in puertos:
    if puerto ==22:
        print(puerto, "--> SSH")
    elif puerto ==80 or puerto==8080:
        print(puerto, " ----HTTP")
    elif puerto ==443:
        print(puerto, "-->HTTPS")
    else:
        print(puerto , "---> Otro puerto")




# los puerto menores a 1024 son puertos reservados: los 
# usan servicios conocidos del sistema

if puerto >= 1024:
    print(puerto, " es un puerto reservado")

