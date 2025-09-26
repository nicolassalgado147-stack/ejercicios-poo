class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.progreso = {}

class Profesor:
    def __init__(self, nombre, instrumento):
        self.nombre = nombre
        self.instrumento = instrumento

class Clase:
    def __init__(self, estudiante, profesor, horario):
        self.estudiante = estudiante
        self.profesor = profesor
        self.horario = horario
