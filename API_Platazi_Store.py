import requests
import json

base_url = "https://api.escuelajs.co/api/v1/"

# ====================================================================
# Funciones para la interfaz de usuario
# ====================================================================

def mostrar_menu():
    """Muestra el menú de opciones para el usuario."""
    print("\n" + "="*50)
    print("API PLATZI FAKE STORE - CRUD")
    print("="*50)
    print("1. GET - Consultar todos los productos.")
    print("2. GET - Consultar productos especificos.")
    print("3. POST - Crear nuevo producto.")
    print("4. PUT - Actualizar producto existente")
    print("5. DELETE - Eliminar producto.")
    print("6. Salir")
    print("="*50)

def consultar_productos():
    """Realiza una solicitud GET para obtener todos los productos y muestra los primeros 5."""
    print("\nCONSULTAR TODOS LOS PRODUCTOS")
    print("="*30)
    
    try:
        response_get = requests.get(f"{base_url}products/")
        datos = response_get.json()
        print("Codigo de Estado:", response_get.status_code)
        print(f"Total de Productos: {len(datos)}")
        
        for i, producto in enumerate(datos[:5]):
            print(f"\nProducto {i+1}:")
            print(f" ID: {producto['id']}")
            print(f" Título: {producto['title']}")
            print(f" Precio: ${producto['price']}")
            if 'category' in producto and producto['category']:
                print(f" Categoria: {producto['category']['name']}")
                
        if len(datos) > 5:
            print(f"\n... y {len(datos) - 5} productos más")
    
    except Exception as e:
        print("Error al consultar productos:", e)

def consultar_producto_especifico():
    """Realiza una solicitud GET para un producto específico por su ID."""
    print("\nCONSULTAR PRODUCTO ESPECÍFICO")
    print("="*30)
    
    try:
        producto_id = input("Ingrese el ID del producto: ")
        
        response_get = requests.get(f"{base_url}products/{producto_id}")
        datos = response_get.json()
        
        print("Código de Estado:", response_get.status_code)
        
        if response_get.status_code == 200:
            print("\nDETALLES DEL PRODUCTO:")
            print(f"ID: {datos['id']}")
            print(f"Título: {datos['title']}")
            print(f"Precio: ${datos['price']}")
            print(f"Descripción: {datos['description']}")
            if 'category' in datos and datos['category']:
                print(f"Categoría: {datos['category']['name']}")
            print("Imágenes:")
            for img in datos['images']:
                print(f" - {img}")
        else:
            print("Producto no encontrado")
                
    except Exception as e:
        print("Error al consultar producto:", e)
        
def crear_producto():
    print("\nCREAR NUEVO PRODUCTO")
    print("="*30)
    
    try:
        title = input("Título del producto: ")
        price = float(input("Precio: "))
        description = input("Descripción: ")
        category_id = int(input("ID de categoría (1-5): "))
        
        # Pide la URL de la imagen (opcional)
        url_imagen = input("URL de la imagen (opcional, presiona Enter para usar una por defecto): ")
        
        # Si el usuario no ingresa una URL, usa una por defecto.
        # De lo contrario, usa la URL proporcionada por el usuario.
        if not url_imagen:
            # Puedes usar una URL de imagen de placeholder o una de prueba
            url_imagen = "https://i.imgur.com/QkF2qpl.jpeg"
            
        new_product = {
            "title": title,
            "price": price,
            "description": description,
            "categoryId": category_id,
            "images": [url_imagen]
        }
        
        response_post = requests.post(f"{base_url}products/", json=new_product)
        datos_post = response_post.json()
        
        print("\nCódigo de Estado:", response_post.status_code)
        
        if response_post.status_code == 201:
            print("¡Producto creado exitosamente!")
            print(f"ID del nuevo producto: {datos_post.get('id')}")
            print(f"Título: {datos_post.get('title')}")
            print(f"Precio: ${datos_post.get('price')}")
            print(f"Imágenes: {datos_post.get('images')}")
        else:
            print("Error al crear el producto")
            print("Mensaje de la API:", datos_post)
            
    except ValueError:
        print("Error: El precio o la categoría debe ser un número válido.")
    except Exception as e:
        print("Error al crear el producto:", e)

def actualizar_producto():
    """Realiza una solicitud PUT para actualizar un producto existente."""
    print("\nACTUALIZAR PRODUCTO")
    print("="*30)
    
    try:
        producto_id = input("ID del producto a actualizar: ")
        
        # Pide los datos de forma opcional
        updates = {}
        title = input("Nuevo título (presiona Enter para omitir): ")
        if title:
            updates["title"] = title
            
        price_str = input("Nuevo precio (presiona Enter para omitir): ")
        if price_str:
            updates["price"] = float(price_str)
            
        description = input("Nueva descripción (presiona Enter para omitir): ")
        if description:
            updates["description"] = description
            
        images_url = input("Nueva URL de imagen (presiona Enter para omitir): ")
        if images_url:
            updates["images"] = [images_url]
        
        if not updates:
            print("No se proporcionaron datos para actualizar.")
            return

        response_put = requests.put(f"{base_url}products/{producto_id}", json=updates)
        datos_put = response_put.json()
        
        print("\nCódigo de Estado:", response_put.status_code)
        
        if response_put.status_code == 200:
            print("¡Producto actualizado exitosamente!")
            print(f"Título: {datos_put.get('title')}")
            print(f"Precio: ${datos_put.get('price')}")
        else:
            print("Error al actualizar el producto")
            print("Mensaje de la API:", datos_put)
            
    except ValueError:
        print("Error: El precio debe ser un número válido.")
    except Exception as e:
        print("Error al actualizar producto:", e)
        
def eliminar_producto():
    """Realiza una solicitud DELETE para eliminar un producto."""
    print("\nELIMINAR PRODUCTO")
    print("="*30)
    
    try:
        producto_id = input("ID del producto a eliminar: ")
        
        # Confirmación de seguridad para evitar eliminaciones accidentales
        confirmar = input(f"¿Está seguro de eliminar el producto {producto_id}? (s/n): ")
        if confirmar.lower() != 's':
            print("Eliminación cancelada")
            return
        
        response_delete = requests.delete(f"{base_url}products/{producto_id}")
        
        print("Código de Estado:", response_delete.status_code)
        
        if response_delete.status_code == 200:
            print("¡Producto eliminado exitosamente!")
        else:
            print("Error al eliminar el producto")
            
    except Exception as e:
        print("Error al eliminar producto:", e)
        
def main():
    """Función principal que controla el flujo del programa."""
    print("Bienvenido al sistema de gestión de productos de Platzi Fake Store")
    
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-6): ")
        
        if opcion == "1":
            consultar_productos()
        elif opcion == "2":
            consultar_producto_especifico()
        elif opcion == "3":
            crear_producto()
        elif opcion == "4":
            actualizar_producto()
        elif opcion == "5":
            eliminar_producto()
        elif opcion == "6":
            print("¡Gracias por usar el sistema! ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Por favor, seleccione 1-6.")
            
        input("\nPresiona Enter para continuar...")

if __name__ == "__main__":
    main()