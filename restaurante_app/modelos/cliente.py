"""
Módulo que define la clase Cliente del sistema de restaurante.

Almacena los datos básicos de un cliente registrado. Se implementa
utilizando el decorador @dataclass, ya que su propósito principal
es contener datos sin requerir lógica de validación compleja.
"""

from dataclasses import dataclass


@dataclass
class Cliente:
    """Representa un cliente registrado en el restaurante."""

    nombre: str
    correo: str
    identificador: str

    def informativo(self):
        """Devuelve una representación legible de los datos del cliente."""
        return (f"Cliente: {self.nombre} | Correo: {self.correo} | "
                f"ID: {self.identificador}")
