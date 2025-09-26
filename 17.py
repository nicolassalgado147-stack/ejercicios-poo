class Empleado:
    def __init__(self, nombre, salario_base):
        self.nombre = nombre
        self.salario_base = salario_base

    def calcular_salario(self):
        return self.salario_base

class EmpleadoTiempoCompleto(Empleado):
    def calcular_salario(self):
        return self.salario_base * 1.2  # bono extra

class EmpleadoMedioTiempo(Empleado):
    def calcular_salario(self):
        return self.salario_base * 0.5  # medio salario

e1 = EmpleadoTiempoCompleto("Ana", 2000)
e2 = EmpleadoMedioTiempo("Luis", 2000)
print(e1.nombre, e1.calcular_salario())
print(e2.nombre, e2.calcular_salario())