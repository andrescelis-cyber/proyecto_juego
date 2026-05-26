def mostrar_productos(productos):
    """
    Muestra los productos disponibles y sus precios.
    """
    print("\n--- PRODUCTOS ---")
    for nombre, precio in productos.items():
        print(nombre, "->", precio)


def calcular_cambio(precio, dinero):
    """
    Calcula cuánto dinero se debe devolver.
    """
    return dinero - precio


# ----------- PROGRAMA PRINCIPAL ------------

"""
Simula una máquina dispensadora sencilla:
- Muestra productos
- Permite elegir uno
- Pide dinero
- Indica si falta dinero o da cambio
"""

productos = {
    "agua": 2000,
    "gaseosa": 3500,
    "papas": 3000,
    "chocolate": 2500,
    "galletas": 1500
}

# Mostrar productos
mostrar_productos(productos)

# Elegir producto
producto = input("\nEscribe el nombre del producto: ")

if producto in productos:
    precio = productos[producto]

    try:
        dinero = float(input("Ingresa el dinero: "))
        
        if dinero < precio:
            print("No alcanza el dinero. Te faltan:", precio - dinero)
        else:
            cambio = calcular_cambio(precio, dinero)
            
            print("Compraste:", producto)
            
            if cambio > 0:
                print("Tu cambio es:", cambio)
            else:
                print("Pago exacto. Gracias.")

    except ValueError:
        print("Debes ingresar un número válido.")

else:
    print("Ese producto no existe.")