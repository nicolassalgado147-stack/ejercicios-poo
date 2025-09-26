class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        return f"Hola, soy {self.nombre}, un {self.especie} de {self.edad} años."

m1 = Mascota("Firulais", "Perro", 3)
m2 = Mascota("Max", "Gato", 2)
m3 = Mascota("Piolín", "Canario", 1)
print(m1.presentarse())
print(m2.presentarse())
print(m3.presentarse())
