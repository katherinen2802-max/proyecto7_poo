"""
Módulo que define la clase Restaurante.

Esta clase de servicio es responsable de administrar las listas de
productos y clientes registrados en el sistema, ofreciendo métodos
para registrar, listar y buscar cada uno de ellos.
"""

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Clase de servicio que gestiona productos y clientes del restaurante."""

    def __init__(self, nombre_restaurante):
        self.nombre_restaurante = nombre_restaurante
        self._productos = []
        self._clientes = []

    # ---------------- productos ----------------
    def registrar_producto(self, producto: Producto):
        """Agrega un nuevo producto a la lista del restaurante."""
        self._productos.append(producto)
        return f"Producto '{producto.nombre}' registrado correctamente."

    def listar_productos(self):
        """Retorna la lista completa de productos registrados."""
        return list(self._productos)

    def buscar_producto(self, nombre):
        """Busca un producto por nombre (sin distinguir mayúsculas)."""
        nombre_normalizado = nombre.strip().lower()
        for producto in self._productos:
            if producto.nombre.lower() == nombre_normalizado:
                return producto
        return None

    # ---------------- clientes ----------------
    def registrar_cliente(self, cliente: Cliente):
        """Agrega un nuevo cliente a la lista del restaurante."""
        self._clientes.append(cliente)
        return f"Cliente '{cliente.nombre}' registrado correctamente."

    def listar_clientes(self):
        """Retorna la lista completa de clientes registrados."""
        return list(self._clientes)

    def buscar_cliente(self, identificador):
        """Busca un cliente por su identificador."""
        identificador_normalizado = identificador.strip().lower()
        for cliente in self._clientes:
            if cliente.identificador.lower() == identificador_normalizado:
                return cliente
        return None
