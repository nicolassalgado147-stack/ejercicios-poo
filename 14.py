import random

class Dado:
    def __init__(self, caras=6):
        self.caras = caras
        self.historial = []

    def lanzar(self):
        resultado = random.randint(1, self.caras)
        self.historial.append(resultado)
        return resultado

    def estadisticas(self):
        return {i: self.historial.count(i) for i in range(1, self.caras + 1)}

dado = Dado()
for _ in range(5):
    print("Lanzamiento:", dado.lanzar())
print("Estadísticas:", dado.estadisticas())
