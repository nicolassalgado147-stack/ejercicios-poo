class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def comer(self, planta):
        print(f"{self.nombre} come {planta}")

# Ejemplo
a = Animal("Conejo")
a.comer("Zanahoria")
