class Paquete:
    def __init__(self, id, destino):
        self.id = id
        self.destino = destino

class Vehiculo:
    def __init__(self, id):
        self.id = id
        self.ruta = []

    def asignar_ruta(self, ruta):
        self.ruta = ruta

# Ejemplo
p1 = Paquete(1, "Bogotá")
v = Vehiculo("Camión 1")
v.asignar_ruta(["Bogotá", "Medellín"])
print("Ruta:", v.ruta)
