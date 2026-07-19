"""
Punto de arranque del sistema de gestión de restaurante.

Desde este archivo se presenta el menú interactivo, se solicitan los
datos al usuario mediante input(), se construyen los objetos del
modelo (Producto, Cliente) y se delega su administración a la clase
de servicio Restaurante.
"""

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu():
    print("===================================")
    print("   SISTEMA DE RESTAURANTE")
    print("===================================")
    print("1. Registrar productos")
    print("2. Listar productos")
    print("3. Buscar producto")
    print()
    print("5. Registrar cliente")
    print("6. Listar clientes")
    print("7. Buscar cliente")
    print()
    print("0. Salir")
    print("===================================")


def registrar_producto(restaurante):
    print("\n--- Registrar producto ---")
    nombre = input("coca cola ")
    categoria = input("bebida ")
    precio = float(input("1.50 "))
    disponible_texto = input("¿Disponible? (s/n): ").strip().lower()
    disponible = disponible_texto == "s"

    try:
        producto = Producto(nombre, categoria, precio, disponible)
        mensaje = restaurante.registrar_producto(producto)
        print(mensaje)
    except ValueError as error:
        print(f"Error al registrar el producto: {error}")


def listar_productos(restaurante):
    print("\n--- Listado de productos ---")
    productos = restaurante.listar_productos()
    if not productos:
        print("No hay productos registrados.")
        return
    for producto in productos:
        print(producto.informativo())


def buscar_producto(restaurante):
    print("\n--- Buscar producto ---")
    nombre = input("Nombre del producto a buscar: ")
    producto = restaurante.buscar_producto(nombre)
    if producto:
        print(producto.informativo())
    else:
        print("Producto no encontrado.")


def registrar_cliente(restaurante):
    print("\n--- Registrar cliente ---")
    nombre = input("Nombre del cliente: ")
    correo = input("Correo del cliente: ")
    identificador = input("Identificador (cédula/ID): ")

    cliente = Cliente(nombre=nombre, correo=correo, identificador=identificador)
    mensaje = restaurante.registrar_cliente(cliente)
    print(mensaje)


def listar_clientes(restaurante):
    print("\n--- Listado de clientes ---")
    clientes = restaurante.listar_clientes()
    if not clientes:
        print("No hay clientes registrados.")
        return
    for cliente in clientes:
        print(cliente.informativo())


def buscar_cliente(restaurante):
    print("\n--- Buscar cliente ---")
    identificador = input("Identificador del cliente a buscar: ")
    cliente = restaurante.buscar_cliente(identificador)
    if cliente:
        print(cliente.informativo())
    else:
        print("Cliente no encontrado.")


def main():
    nombre_restaurante = input("Ingrese el nombre del restaurante: ")
    restaurante = Restaurante(nombre_restaurante)

    opciones = {
        "1": registrar_producto,
        "2": listar_productos,
        "3": buscar_producto,
        "5": registrar_cliente,
        "6": listar_clientes,
        "7": buscar_cliente,
    }

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "0":
            print("Saliendo del sistema. ¡Hasta pronto!")
            break

        accion = opciones.get(opcion)
        if accion:
            accion(restaurante)
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
