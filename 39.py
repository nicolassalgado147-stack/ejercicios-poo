class Proyecto:
    def __init__(self, nombre):
        self.nombre = nombre
        self.tareas = []

class Tarea:
    def __init__(self, nombre, responsable):
        self.nombre = nombre
        self.responsable = responsable
        self.completada = False

class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre

class Equipo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.miembros = []