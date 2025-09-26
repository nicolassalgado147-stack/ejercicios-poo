from datetime import date, timedelta

class Libro:
    def __init__(self, titulo):
        self.titulo = titulo

class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Prestamo:
    def __init__(self, libro, usuario, dias=7):
        self.libro = libro
        self.usuario = usuario
        self.fecha_vencimiento = date.today() + timedelta(days=dias)

    def multa(self):
        hoy = date.today()
        if hoy > self.fecha_vencimiento:
            return (hoy - self.fecha_vencimiento).days * 1000
        return 0

l = Libro("Python Avanzado")
u = Usuario("Ana")
p = Prestamo(l, u, 3)
print("Multa:", p.multa())
