# import requests
# base_url = "https://jsonplaceholder.typicode.com"

#Endpoint GET:Consultar Usuarios

# response_get = requests.get(f"{base_url}/users")
# print("GET USERS")
# print("Codigo de Estado:", response_get.status_code)
# print("Respuesta JSON:", response_get.json())

#Endpoint POST: Crear un nuevo 

# new_user = {
#         "name": "Jessica Alfonso",
# 		"username": "Jessy",
# 		"email": "jessicalfonso5436@gmail.com"
# }
# response_post = requests.post(f"{base_url}/users", json=new_user)
# print("\nPOST USERS")
# print("Codigo de Estado:", response_post.status_code)
# print("Respuesta JSON:", response_post.json())

#Endpoint PUT: Actualizar un usuario existente

# update_user = {
#         "name": "Juana Lopez",
# 		"username": "Juanita",
# 		"email": "juana5436@gmail.com"
# }

# response_put = requests.put(f"{base_url}/users/3", json=update_user)
# print("\nPUT USERS")
# print("Codigo de Estado:", response_put.status_code)    
# print("Respuesta JSON:", response_put.json())

#Endpoint DELETE: Eliminar un usuario

# delete_user = requests.delete(f"{base_url}/users/1")
# print("\nDELETE USERS")
# print("Codigo de Estado:", delete_user.status_code)
# print("Respuesta JSON:", delete_user.json())