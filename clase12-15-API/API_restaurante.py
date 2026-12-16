# consulta a un API

import requests

# llamo o almaceno la URL del endpoint o servicio a consultar

url="https://www.themealdb.com/api/json/v1/1/random.php"

try:
    #hacer el pedifo get al endpoit
    respuesta= requests.get(url, timeout=10) # tiempo de espera de la respuesta

    #mostrar eel codigo de estado si es 200 = todo esta OK
    print("Codigo de estado:", respuesta.status_code)

    #Si el servidor respondio con error aqui podemos lanzar una excepcion

    respuesta.raise_for_status()

    ## convertir el texto json de la repsuesta a un diccionaerio en python

    datos= respuesta.json()

    #tomar el primer plato consultado

    plato=datos["meals"][0]

    # mostramos los datos principales del plato

    print("+++++++++++ Plato del dia ++++++++++")
    print("Plato: ",plato["strMeal"])
    print("Categoria:",plato["strCategory"])
    print("Pais:", plato["strArea"])


except requests.exceptions.Timeout:
    print("La API tarda demasiado en responder")
except requests.exceptions.ConnectionError:
    print("probema de conexion a internet")
except requests.exceptions.HTTPError as error:
    print("el api repsondi con error",error)