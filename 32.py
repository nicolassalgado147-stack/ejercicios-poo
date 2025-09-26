class Paciente:
    def __init__(self, nombre, historial=""):
        self.nombre = nombre
        self.historial = historial

class Doctor:
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

class Cita:
    def __init__(self, paciente, doctor, fecha):
        self.paciente = paciente
        self.doctor = doctor
        self.fecha = fecha