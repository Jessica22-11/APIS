import requests

base_url = "https://api.escuelajs.co/api/v1/products"

def get_all_products():
    response = requests.get(f"{base_url}?offset=0&limit=10")
    if response.status_code == 200:
        products = response.json()
        print("\n📦 Lista de productos:")
        for p in products:
            print(f"ID: {p['id']} | {p['title']} | ${p['price']}")
    else:
        print("❌ Error al consultar productos.")

def get_product_by_id():
    product_id = input("Ingrese el ID del producto: ").strip()
    response = requests.get(f"{base_url}/{product_id}")

    if response.status_code == 200:
        product = response.json()
        print(f"\n🔎 Producto encontrado:")
        print(f"ID: {product.get('id')}")
        print(f"Título: {product.get('title')}")
        print(f"Precio: ${product.get('price')}")
        print(f"Descripción: {product.get('description')}")
    elif response.status_code == 404:
        print("❌ Ese producto ya no existe en la API.")
    else:
        print(f"⚠️ Error inesperado: {response.status_code}")

def create_product():
    title = input("Ingrese el nombre del producto: ")
    price = int(input("Ingrese el precio del producto: "))
    description = input("Ingrese la descripción del producto: ")
    categoryId = int(input("Ingrese el ID de la categoría (1-5): "))
    image_url = input("Ingrese la URL de la imagen del producto: ")

    new_product = {
        "title": title,
        "price": price,
        "description": description,
        "categoryId": categoryId,
        "images": [image_url]
    }

    response = requests.post(base_url, json=new_product)

    if response.status_code == 201:
        product = response.json()
        print("\n✅ Producto creado exitosamente:")
        print(f"ID: {product['id']}")
        print(f"Nombre: {product['title']}")
        print(f"Precio: ${product['price']}")
        print(f"Descripción: {product['description']}")
    else:
        print("❌ Error al crear el producto.")
        print("Código:", response.status_code)
        print("Respuesta:", response.text)

import requests

base_url = "https://api.escuelajs.co/api/v1/products"

def update_product():
    product_id = int(input("Ingrese el ID del producto a actualizar: "))
    title = input("Nuevo título: ")
    price = int(input("Nuevo precio: "))
    description = input("Nueva descripción: ")
    categoryId = int(input("Nuevo ID de categoría: "))  
    image_url = input("Nueva URL de la imagen: ")

    product_updated = {
        "title": title,
        "price": price,
        "description": description,
        "categoryId": categoryId,
        "images": [image_url]
    }

    headers = {"Content-Type": "application/json"}
    response = requests.put(f"{base_url}/{product_id}", json=product_updated, headers=headers)

    if response.status_code == 200:
        print("✅ Producto actualizado:", response.json())
    else:
        print("❌ Error al actualizar producto.")
        print("Código:", response.status_code)
        print("Respuesta:", response.text)



def delete_product():
    product_id = input("Ingrese el ID del producto a eliminar: ")
    response = requests.delete(f"{base_url}/{product_id}")
    if response.status_code == 200:
        print("✅ Producto eliminado:", response.json())
    else:
        print("❌ Error al eliminar producto.")
        print("Código:", response.status_code)
        print("Respuesta:", response.text)

def menu():
    while True:
        print("\n========== API PLATZI FAKE STORE - CRUD ==========")
        print("1. GET - Consultar todos los productos")
        print("2. GET - Consultar producto específico")
        print("3. POST - Crear nuevo producto")
        print("4. PUT - Actualizar producto existente")
        print("5. DELETE - Eliminar producto")
        print("6. Salir")
        opcion = input("Seleccione una opción (1-6): ")

        if opcion == "1":
            get_all_products()
        elif opcion == "2":
            get_product_by_id()
        elif opcion == "3":
            create_product()
        elif opcion == "4":
            update_product()
        elif opcion == "5":
            delete_product()
        elif opcion == "6":
            print("👋 Saliendo del sistema...")
            break
        else:
            print("⚠️ Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    menu()