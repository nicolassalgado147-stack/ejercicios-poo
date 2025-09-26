class Vehiculo:
    def __init__(self, placa):
        self.placa = placa

class Ruta:
    def __init__(self, origen, destino, horario):
        self.origen = origen
        self.destino = destino
        self.horario = horario

class Pasajero:
    def __init__(self, nombre):
        self.nombre = nombre