class Avatar:
    def __init__(self, nombre):
        self.nombre = nombre
        self.objetos = []

    def interactuar(self, objeto):
        print(f"{self.nombre} interactúa con {objeto}")

# Ejemplo
a = Avatar("Player1")
a.interactuar("Espada mágica")
