import random

class Accion:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def fluctuar(self):
        cambio = random.uniform(-0.1, 0.1)
        self.precio *= (1 + cambio)
        return round(self.precio, 2)

# Ejemplo
a = Accion("TechCorp", 100)
for _ in range(5):
    print("Nuevo precio:", a.fluctuar())
