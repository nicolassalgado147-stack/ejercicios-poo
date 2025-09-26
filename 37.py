class Hotel:
    def __init__(self, nombre):
        self.nombre = nombre
        self.habitaciones = []

class Habitacion:
    def __init__(self, numero):
        self.numero = numero
        self.disponible = True

class Reserva:
    def __init__(self, habitacion, huesped):
        self.habitacion = habitacion
        self.huesped = huesped
        habitacion.disponible = False

class Huesped:
    def __init__(self, nombre):
        self.nombre = nombre