class Paciente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.historial = []

    def agregar_tratamiento(self, tratamiento):
        self.historial.append(tratamiento)

# Ejemplo
p = Paciente("Carlos")
p.agregar_tratamiento("Antibióticos")
print("Historial médico:", p.historial)
