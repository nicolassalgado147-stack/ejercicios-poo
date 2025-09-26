class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.calificaciones = []

    def agregar_nota(self, nota):
        self.calificaciones.append(nota)

    def promedio(self):
        return sum(self.calificaciones) / len(self.calificaciones) if self.calificaciones else 0

e = Estudiante("Ana")
e.agregar_nota(5)
e.agregar_nota(4)
print(e.promedio())
