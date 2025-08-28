import requests

#API KEY de OpenWeatherMap
API_KEY = "c7cdee2d6115d6df539b11d0adde85ab"

#Ciudada para consultar el clima
ciudad = "Sogamoso"

#URL de la API con la ciudad y la API KEY
url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"

#Realizar la petición GET a la API
response = requests.get(url)

#Verificar si la respuesta fue exitosa
if response.status_code == 200:
    datos = response.json()
    
    #Extraer datos relevantes
    temperatura = datos['main']['temp']
    humedad = datos["main"]["humidity"]
    descripcion = datos["weather"][0]["description"]
    
    #Imprimir la información del clima
    print(f"🌎 Clima en {ciudad}:")
    print(f"🌡️ Temperatura: {temperatura}°C")
    print(f"💧Humedad: {humedad}%")
    print(f"⛅Descripción: {descripcion.capitalize()}")
else:
    print("❌Error al obtener los datos del clima.")
