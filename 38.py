class Curso:
    def __init__(self, titulo):
        self.titulo = titulo
        self.modulos = []

class Modulo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.lecciones = []

class Leccion:
    def __init__(self, titulo):
        self.titulo = titulo

class EstudianteCurso:
    def __init__(self, nombre):
        self.nombre = nombre
        self.progreso = {}