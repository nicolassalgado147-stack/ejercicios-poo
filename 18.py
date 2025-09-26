import math

class Forma:
    def area(self): pass
    def perimetro(self): pass

class Poligono(Forma): 
    pass

class Triangulo(Poligono):
    def __init__(self, base, altura, lado1, lado2, lado3):
        self.base = base
        self.altura = altura
        self.lados = [lado1, lado2, lado3]

    def area(self):
        return (self.base * self.altura) / 2

    def perimetro(self):
        return sum(self.lados)

class Cuadrado(Poligono):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2

    def perimetro(self):
        return 4 * self.lado

class Pentagono(Poligono):
    def __init__(self, lado, apotema):
        self.lado = lado
        self.apotema = apotema

    def area(self):
        return (5 * self.lado * self.apotema) / 2

    def perimetro(self):
        return 5 * self.lado

t = Triangulo(4, 3, 3, 4, 5)
c = Cuadrado(5)
p = Pentagono(6, 4)
print("Triángulo:", t.area(), t.perimetro())
print("Cuadrado:", c.area(), c.perimetro())
print("Pentágono:", p.area(), p.perimetro())