# Importamos el servicio principal y los modelos para instanciar los objetos
from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def ejecutar_sistema() -> None:
    # 1. Instanciar el servicio principal del restaurante
    mi_restaurante = Restaurante("La Cuchara de Oro")

    # 2. Crear al menos dos objetos de cada modelo (Producto y Cliente)
    producto_uno = Producto(nombre="Ceviche Mixto", precio=12.50, disponible=True)
    producto_dos = Producto(nombre="Limonada Imperial", precio=3.00, disponible=True)
    producto_tres = Producto(nombre="Torta de Tres Leches", precio=4.50, disponible=False)

    cliente_uno = Cliente(nombre_completo="Carlos Mendoza", numero_mesa=5, es_cliente_frecuente=True)
    cliente_dos = Cliente(nombre_completo="Ana Rodríguez", numero_mesa=12, es_cliente_frecuente=False)

    # 3. Agregar los objetos creados a las listas del servicio principal
    mi_restaurante.registrar_producto(producto_uno)
    mi_restaurante.registrar_producto(producto_dos)
    mi_restaurante.registrar_producto(producto_tres)

    mi_restaurante.registrar_cliente(cliente_uno)
    mi_restaurante.registrar_cliente(cliente_dos)

    # 4. Mostrar la información registrada de forma organizada en la consola
    mi_restaurante.mostrar_reporte_general()

# Validamos que el archivo se ejecute de forma directa
if __name__ == "__main__":
    ejecutar_sistema()