class Materia:
    def __init__(self, nombre, peso):
        self.nombre = nombre
        self.peso = peso

class Calificacion:
    def __init__(self, materia, nota):
        self.materia = materia
        self.nota = nota

class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.calificaciones = []

    def agregar_calificacion(self, calificacion):
        self.calificaciones.append(calificacion)

    def promedio(self):
        total = sum(c.nota * c.materia.peso for c in self.calificaciones)
        pesos = sum(c.materia.peso for c in self.calificaciones)
        return total / pesos if pesos else 0

m1 = Materia("Matemáticas", 3)
m2 = Materia("Historia", 2)
e = Estudiante("Carlos")
e.agregar_calificacion(Calificacion(m1, 4.5))
e.agregar_calificacion(Calificacion(m2, 3.5))
print("Promedio ponderado:", e.promedio())
