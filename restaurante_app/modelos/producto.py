class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(self, nombre: str, precio: float, disponible: bool):
        # Atributos con tipos de datos básicos y nombres descriptivos
        self.nombre: str = nombre
        self.precio: float = precio
        self.disponible: bool = disponible

    def __str__(self) -> str:
        # Representación en texto del objeto para cuando sea impreso
        estado: str = "Disponible" if self.disponible else "Agotado"
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f} | Estado: {estado}"