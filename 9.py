import math

class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self): return math.pi * self.radio ** 2
    def circunferencia(self): return 2 * math.pi * self.radio
    def comparar(self, otro):
        return "Iguales" if self.radio == otro.radio else "Diferentes"

c1 = Circulo(5)
c2 = Circulo(7)
print(c1.area(), c1.circunferencia(), c1.comparar(c2))
