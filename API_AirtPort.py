import requests

def calcular_distancia(token, origen, destino):
    url = "https://airportgap.com/api/airports/distance"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    body = {
        "from": origen,
        "to": destino
    }
    
    response = requests.post(url, json=body, headers=headers)
    
    if response.status_code == 200:
        datos = response.json()
        distancia = datos["data"]["attributes"]["kilometers"]
        aeropuerto_origen = datos["data"]["attributes"]["from_airport"]
        aeropuerto_destino = datos["data"]["attributes"]["to_airport"]
        
        print("\n✅ Distancia Calculada Correctamente:\n")
        
        print(f"🛫 Aeropuerto De Origen: {aeropuerto_origen['name']}")
        print(f"🌆 Ciudad: {aeropuerto_origen['city']},")
        print(f"🌎 País: {aeropuerto_origen['country']}")
        print(f"✈️ Código IATA: {aeropuerto_origen['iata']}")
        
        print("\n\n")
        
        print(f"🛬 Aeropuerto De Destino: {aeropuerto_destino['name']}")
        print(f"🌆 Ciudad: {aeropuerto_destino['city']},")
        print(f"🌎 País: {aeropuerto_destino['country']}")
        print(f"✈️ Código IATA: {aeropuerto_destino['iata']}")
        
        print(f"\n📏 Distancia: {distancia:.2f} km\n")
        
    else:
        print("\n❌ Error al calcular la distancia. Verifica los códigos IATA y el token.\n")
        print(f"Código de estado: {response.status_code}")
        print(f"Respuesta: {response.text}")
        

def main():
    print("🗺️ Aplicación con AirportGap para saber Distancia entre Aeropuertos")
    token = input("🔑 Ingresa tu Token de AirportGap: ")
    origen = input("🛫 Ingresa el código IATA del aeropuerto de origen: ").upper()
    destino = input("🛬 Ingresa el código IATA del aeropuerto de destino: ").upper()
    
    calcular_distancia(token, origen, destino)
    

if __name__ == "__main__":
    main()