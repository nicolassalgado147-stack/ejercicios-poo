class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class Carrito:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto, cantidad):
        self.productos.append((producto, cantidad))

    def total(self):
        return sum(p.precio * c for p, c in self.productos)

class Orden:
    def __init__(self, usuario, carrito):
        self.usuario = usuario
        self.carrito = carrito
        self.estado = "Pendiente"

class Pago:
    def __init__(self, orden, metodo):
        self.orden = orden
        self.metodo = metodo
