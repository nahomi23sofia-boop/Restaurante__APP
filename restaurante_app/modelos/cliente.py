class Cliente:
    """Representa a una persona registrada en el sistema del restaurante."""

    def __init__(self, nombre_completo: str, numero_mesa: int, es_cliente_frecuente: bool):
        # Inicialización de atributos con sus respectivas anotaciones de tipo
        self.nombre_completo: str = nombre_completo
        self.numero_mesa: int = numero_mesa
        self.es_cliente_frecuente: bool = es_cliente_frecuente

    def __str__(self) -> str:
        # Retorna la información del cliente formateada de forma clara
        tipo_cliente: str = "Frecuente" if self.es_cliente_frecuente else "Regular"
        return f"Cliente: {self.nombre_completo} | Mesa: {self.numero_mesa} | Tipo: {tipo_cliente}"