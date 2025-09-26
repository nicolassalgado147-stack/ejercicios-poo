class Categoria:
    def __init__(self, nombre):
        self.nombre = nombre

class Producto:
    def __init__(self, nombre, categoria, stock):
        self.nombre = nombre
        self.categoria = categoria
        self.stock = stock

class Inventario:
    def __init__(self):
        self.productos = []

    def agregar(self, producto):
        self.productos.append(producto)

    def buscar(self, nombre):
        return [p for p in self.productos if nombre.lower() in p.nombre.lower()]

    def reporte_stock(self):
        return {p.nombre: p.stock for p in self.productos}

inv = Inventario()
inv.agregar(Producto("Laptop", Categoria("Electrónica"), 10))
inv.agregar(Producto("Mouse", Categoria("Electrónica"), 50))
print(inv.reporte_stock())