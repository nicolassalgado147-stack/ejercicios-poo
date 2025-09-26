class Instrumento:
    def tocar(self): pass

class Guitarra(Instrumento):
    def tocar(self): return "Rasgueando la guitarra 🎸"

class Piano(Instrumento):
    def tocar(self): return "Tocando el piano 🎹"

class Bateria(Instrumento):
    def tocar(self): return "Golpeando la batería 🥁"

i1 = Guitarra()
i2 = Piano()
i3 = Bateria()
print(i1.tocar())
print(i2.tocar())
print(i3.tocar())