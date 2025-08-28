import requests


aeropuerto_origen = input("Ingrese el cÓdigo IATA del aeropuerto de Origen: ejm:(BOG): ").upper(),
aeropuerto_destino = input("Ingrese el código IATA del aeropuerto de Destino: ejm:(MEX): ").upper()


def obtener_datos_aeropuertos(aeropuerto_origen, aeropuerto_destino):
    url = "https://airportgap.com/api/airports/distance"
    data = {"from": aeropuerto_origen,
            "to": aeropuerto_destino}
    response = requests.post(url, data=data)

    if response.status_code == 200:
        datos = response.json()
        
        name_origen = datos["data"]["attributes"]["from_airport"]["name"]
        city_origen = datos["data"]["attributes"]["from_airport"]["city"]
        country_origen = datos["data"]["attributes"]["from_airport"]["country"]
        iata_origen = datos["data"]["attributes"]["from_airport"]["iata"]
        distancia = (datos["data"]["attributes"]["kilometers"], "km")
        
        name_destino = datos["data"]["attributes"]["to_airport"]["name"]
        city_destino= datos["data"]["attributes"]["to_airport"]["city"]
        country_destino = datos["data"]["attributes"]["to_airport"]["country"]
        iata_destino = datos["data"]["attributes"]["to_airport"]["iata"]
        
        
        print(f"El nombre del aeropuerto de origen es: {name_origen}")
        print(f"La ciudad de origen es: {city_origen}")
        print(f"El pais de origen es: {country_origen}")
        print(f"El codigo IATA de origen es: {iata_origen}")
        print(f"La distancia entre los aeropuestos es de: {distancia}kilometros")
        print(f"El nombre del aeropuerto de destino es: {name_destino}")
        print(f"La ciudad de destino es: {city_destino}")
        print(f"El pais de destino es: {country_destino}")
        print(f"El codigo IATA de destino es: {iata_destino}")
        
    else:
        print({"error": "Airport not found", "status": response.status_code})
obtener_datos_aeropuertos(aeropuerto_origen, aeropuerto_destino)