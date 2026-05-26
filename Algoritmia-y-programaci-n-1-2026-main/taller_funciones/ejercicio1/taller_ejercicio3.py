# ----------- LAS FUNCIONES DEL INVENTARIO ------------

def agregar_producto(diccionario, nombre, cantidad, precio):
    """
    Agrega o actualiza un producto en el inventario.

    Parámetros:
    diccionario (dict): Inventario donde se almacenan los productos.
    nombre (str): Nombre del producto (clave del diccionario).
    cantidad (int): Cantidad disponible del producto.
    precio (float): Precio unitario del producto.

    Retorna:
    None: Modifica el diccionario directamente.
    """
    diccionario[nombre] = {
        "cantidad": cantidad,
        "precio": precio
    }


def eliminar_producto(diccionario, nombre):
    """
    Elimina un producto del inventario si existe.

    Parámetros:
    diccionario (dict): Inventario de productos.
    nombre (str): Nombre del producto a eliminar.

    Retorna:
    None: Modifica el diccionario directamente.
    """
    if nombre in diccionario:
        del diccionario[nombre]
    else:
        print("El producto no existe")


def calcular_valor_total(diccionario):
    """
    Calcula el valor total del inventario.

    Parámetros:
    diccionario (dict): Inventario con productos, cantidades y precios.

    Retorna:
    float: Suma total del valor del inventario (cantidad * precio por producto).
    """
    total = 0

    for producto in diccionario:
        cantidad = diccionario[producto]["cantidad"]
        precio = diccionario[producto]["precio"]
        total += cantidad * precio

    return total


def mostrar_inventario(diccionario):
    """
    Muestra en consola todos los productos del inventario.

    Parámetros:
    diccionario (dict): Inventario de productos.

    Retorna:
    None: Imprime la información en consola.
    """
    if not diccionario:
        print("Inventario vacío")
        return

    for producto, datos in diccionario.items():
        print(f"{producto} -> Cantidad: {datos['cantidad']} | Precio: {datos['precio']}")


# ----------- PROGRAMA PRINCIPAL ------------

inventario = {}

while True:
    print("\n--- INVENTARIO ---")
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Mostrar inventario")
    print("4. Valor total")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        nombre = input("Nombre del producto: ")
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio: "))

        agregar_producto(inventario, nombre, cantidad, precio)

    elif opcion == "2":
        nombre = input("Nombre del producto a eliminar: ")
        eliminar_producto(inventario, nombre)

    elif opcion == "3":
        mostrar_inventario(inventario)

    elif opcion == "4":
        total = calcular_valor_total(inventario)
        print("Valor total del inventario:", total)

    elif opcion == "5":
        print("Saliendo...")
        break

    else:
        print("Opción inválida")