from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    
    
    """Administra las listas de productos y clientes registrados."""

    def __init__(self, nombre_restaurante: str):
        self.nombre_restaurante: str = nombre_restaurante
       
        self.lista_productos: list[Producto] = []
        self.lista_clientes: list[Cliente] = []

    def registrar_producto(self, nuevo_producto: Producto) -> None:
        """Método para agregar un objeto Producto a la lista."""
        self.lista_productos.append(nuevo_producto)

    def registrar_cliente(self, nuevo_cliente: Cliente) -> None:
        """Método para agregar un objeto Cliente a la lista."""
        self.lista_clientes.append(nuevo_cliente)

    def mostrar_reporte_general(self) -> None:
        """Muestra en consola la información organizada de todo el restaurante."""
        print(f"\n=== REPORTE DE GESTIÓN: {self.nombre_restaurante.upper()} ===")
        
        print("\n--- MENÚ DE PRODUCTOS ---")
        if not self.lista_productos:
            print("No hay productos registrados.")
        for producto in self.lista_productos:
            print(producto) 

        print("\n--- CLIENTES EN SALA ---")
        if not self.lista_clientes:
            print("No hay clientes registrados.")
        for cliente in self.lista_clientes:
            print(cliente)  
        print("=" * 40)