import requests

base_url = "https://jsonplaceholder.typicode.com"

# Endpoint GET: Consultar Usuarios

response_get = requests.get(f"{base_url}/users")
print("\nGET USERS")
print("Codigo de Estado:", response_get.status_code)
print("Respuesta JSON:", response_get.json())

# Endpoint POST: Crear un nuevo usuario

import requests
base_url = "https://jsonplaceholder.typicode.com"
new_user = {
            "name": "Juan Pérez",
            "username": "juanp",
            "email": "juanp@example.com"
}

response_post = requests.post(f"{base_url}/users", json=new_user)
print("\n POST USERS")
print("Codigo de Estado:", response_post.status_code)
print("Respuesta JSON:", response_post.json())

# Endpoint PUT: Actualizar usuario

user_update = {
            "name": "Anderson Forero",
            "username": "anderf",
            "email": "anderf@gmail.com",
}

response_put = requests.put(f"{base_url}/users/1", json=user_update)
print("\n PUT_USERS")
print("Codigo de Estado:", response_put.status_code)
print("Respuesta JSON", response_put.json())


# Endpoint DELETE: Eliminar usuario

response_delete = requests.delete(f"{base_url}/users/1")
print("\nDELETE /users/1")
print("Código de Estado:", response_delete.status_code)
print("Respuesta JSON:", response_delete.json())