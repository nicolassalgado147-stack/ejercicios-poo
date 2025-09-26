class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def aplicar_descuento(self, porcentaje):
        self.precio -= self.precio * (porcentaje / 100)

p = Producto(1, "Camiseta", 50000, 10)
p.aplicar_descuento(10)
print(p.precio)
