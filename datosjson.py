import json

# Punto 1: Abrir el archivo y guardarlo en la variable json_file
with open('myfile.json', 'r') as json_file:
    
    # Punto 2: Cargar el contenido en un string llamado ourjson
    ourjson = json.load(json_file)

# Punto 3: Imprimir el token y el tiempo de caducidad
print("Token de acceso: " + ourjson['access_token'])
print("Tiempo restante (segundos): " + str(ourjson['expires_in']))
