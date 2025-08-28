import requests

def obtener_clima(api_key, ciudad):
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={api_key}&units=metric&lang=es"
    response = requests.get(url)

    if response.status_code == 200:
        datos = response.json()
        clima = {
            "ciudad": datos['name'],
            "pais": datos['sys']['country'],
            "temperatura": datos['main']['temp'],
            "sensacion": datos['main']['feels_like'],
            "temp_min": datos['main']['temp_min'],
            "temp_max": datos['main']['temp_max'],
            "humedad": datos['main']['humidity'],
            "descripcion": datos['weather'][0]['description'],
            "viento": datos['wind']['speed'],
            "nubosidad": datos['clouds']['all'],
            "lat": datos['coord']['lat'],
            "lon": datos['coord']['lon']
        }
        return clima
    else:
        return None


def main():
    print("🌎 Aplicación de Clima con OpenWeatherMap")
    api_key = input("🔑 Ingresa tu API Key: ")
    ciudad = input("🏙️ Ingresa el nombre de la ciudad: ")

    clima = obtener_clima(api_key, ciudad)

    if clima:
        print("\n✅ Datos del clima obtenidos:")
        print(f"📍 Ciudad: {clima['ciudad']} ({clima['pais']})")
        print(f"🌡️ Temperatura: {clima['temperatura']}°C")
        print(f"🥵 Sensación térmica: {clima['sensacion']}°C")
        print(f"🔼 Temp Máx: {clima['temp_max']}°C")
        print(f"🔽 Temp Mín: {clima['temp_min']}°C")
        print(f"💧 Humedad: {clima['humedad']}%")
        print(f"⛅ Descripción: {clima['descripcion'].capitalize()}")
        print(f"💨 Viento: {clima['viento']} m/s")
        print(f"☁️ Nube: {clima['nubosidad']}%")
        print(f"📌 Coordenadas: Lat {clima['lat']}, Lon {clima['lon']}")
    else:
        print("\n❌ Error: No se pudo obtener la información del clima.")
        print("   Verifica tu API Key o el nombre de la ciudad.")


if __name__ == "__main__":
    main()
