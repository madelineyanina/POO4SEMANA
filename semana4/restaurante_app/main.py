#programa principal del sistema del restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

#creo el productos
producto1 = Producto(
    "Amburgeza",
    3.50,
    "comida"
)
producto2 = Producto(
    "Queso de leche",
    5.25,
    "postre"
)
#creo al cliente
cliente1 = Cliente(
    "Kleverson",
    "1243756987",
    "0967131885"
)
#creo el restaurante
restaurante = Restaurante()

#agrego los datos
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

restaurante.agregar_clientes(cliente1)

#muestro la informacion
restaurante.mostrar_productos()
restaurante.mostrar_cliente()
    