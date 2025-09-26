class Producto:
    def __init__(self, nombre, stock):
        self.nombre = nombre
        self.stock = stock

    def predecir_stock(self, ventas_promedio):
        return self.stock - ventas_promedio

# Ejemplo
p = Producto("Laptop", 50)
print("Stock previsto tras ventas:", p.predecir_stock(10))
