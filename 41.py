class Cuenta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto

    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
        else:
            print("Fondos insuficientes")

class Prestamo:
    def __init__(self, monto, interes):
        self.monto = monto
        self.interes = interes

    def calcular_total(self):
        return self.monto * (1 + self.interes)

c = Cuenta("Daniel", 1000)
c.depositar(500)
print("Saldo:", c.saldo)

p = Prestamo(1000, 0.1)
print("Préstamo total a pagar:", p.calcular_total())
