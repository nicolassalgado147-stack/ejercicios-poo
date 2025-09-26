import random

class Neurona:
    def __init__(self, pesos):
        self.pesos = pesos

    def predecir(self, entrada):
        suma = sum(e * p for e, p in zip(entrada, self.pesos))
        return 1 if suma > 0 else 0

# Ejemplo
n = Neurona([0.5, -0.2, 0.3])
print("Predicción:", n.predecir([1, 0, 1]))
