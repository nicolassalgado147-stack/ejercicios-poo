# Nicolas Salgado
class CuentaBanco:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def depositar(self, cantidad):
        self.saldo += cantidad

    def retirar(self, cantidad):
        if cantidad <= self.saldo:
            self.saldo -= cantidad
        else:
            print("Fondos insuficientes")

class CuentaAhorros(CuentaBanco):
    def __init__(self, saldo=0, interes=0.02):
        super().__init__(saldo)
        self.interes = interes

    def aplicar_interes(self):
        self.saldo += self.saldo * self.interes

class CuentaCorriente(CuentaBanco):
    def __init__(self, saldo=0, sobregiro=500):
        super().__init__(saldo)
        self.sobregiro = sobregiro

    def retirar(self, cantidad):
        if cantidad <= self.saldo + self.sobregiro:
            self.saldo -= cantidad
        else:
            print("Límite de sobregiro excedido")

ahorro = CuentaAhorros(1000)
ahorro.aplicar_interes()
print("Saldo ahorro:", ahorro.saldo)

corriente = CuentaCorriente(1000)
corriente.retirar(1300)
print("Saldo corriente:", corriente.saldo)
