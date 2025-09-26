class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def describir(self):
        return f"{self.marca} {self.modelo}"

class Carro(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    def describir(self):
        return f"Carro: {self.marca} {self.modelo}, {self.puertas} puertas"

class Motocicleta(Vehiculo):
    def describir(self):
        return f"Motocicleta: {self.marca} {self.modelo}"

class Bicicleta(Vehiculo):
    def __init__(self, marca, modelo, tipo):
        super().__init__(marca, modelo)
        self.tipo = tipo

    def describir(self):
        return f"Bicicleta {self.tipo}: {self.marca} {self.modelo}"

v1 = Carro("Toyota", "Corolla", 4)
v2 = Motocicleta("Yamaha", "R3")
v3 = Bicicleta("GW", "AllTerra", "Montaña")
print(v1.describir())
print(v2.describir())
print(v3.describir())
