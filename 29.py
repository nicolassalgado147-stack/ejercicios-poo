class Recurso:
    def __init__(self, nombre):
        self.nombre = nombre

class Reserva:
    def __init__(self, recurso, usuario, fecha):
        self.recurso = recurso
        self.usuario = usuario
        self.fecha = fecha

class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

u = Usuario("Pedro")
sala = Recurso("Sala A")
reserva = Reserva(sala, u, "2025-09-25")
print(f"{u.nombre} reservó {sala.nombre} el {reserva.fecha}")