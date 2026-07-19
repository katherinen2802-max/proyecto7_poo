"""
Módulo que define la clase Producto del sistema de restaurante.

Representa un producto disponible en el restaurante (plato, bebida,
postre, etc.). Se implementa con un constructor tradicional (__init__)
y controla el acceso a sus atributos mediante @property y @setter,
aplicando validaciones básicas sobre cada uno de ellos.
"""


class Producto:
    """Representa un producto ofrecido por el restaurante."""

    def __init__(self, nombre, categoria, precio, disponible=True):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    # ---------------- nombre ----------------
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if valor is None or not str(valor).strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        self._nombre = str(valor).strip()

    # ---------------- categoria ----------------
    @property
    def categoria(self):
        return self._categoria

    @categoria.setter
    def categoria(self, valor):
        if valor is None or not str(valor).strip():
            raise ValueError("La categoría del producto no puede estar vacía.")
        self._categoria = str(valor).strip()

    # ---------------- precio ----------------
    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        try:
            valor_numerico = float(valor)
        except (TypeError, ValueError):
            raise ValueError("El precio debe ser un valor numérico.")
        if valor_numerico <= 0:
            raise ValueError("El precio del producto debe ser mayor que cero.")
        self._precio = valor_numerico

    # ---------------- disponible ----------------
    @property
    def disponible(self):
        return self._disponible

    @disponible.setter
    def disponible(self, valor):
        self._disponible = bool(valor)

    def informativo(self):
        """Devuelve una representación legible de los datos del producto."""
        estado = "Disponible" if self.disponible else "No disponible"
        return (f"Producto: {self.nombre} | Categoría: {self.categoria} | "
                f"Precio: ${self.precio:.2f} | Estado: {estado}")

    def __str__(self):
        return self.informativo()
