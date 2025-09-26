class ProductoCarrito:
    def __init__(self, nombre, precio, cantidad=1, descuento=0):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.descuento = descuento  # %

    def subtotal(self):
        return self.cantidad * self.precio * (1 - self.descuento / 100)

class CarritoCompras:
    def __init__(self):
        self.productos = []

    def agregar(self, producto):
        self.productos.append(producto)

    def total(self):
        return sum(p.subtotal() for p in self.productos)

carrito = CarritoCompras()
carrito.agregar(ProductoCarrito("Camisa", 50000, 2, 10))
carrito.agregar(ProductoCarrito("Zapatos", 120000, 1))
print("Total compra:", carrito.total())