class CuentaBanco:
    def __init__(self, saldo=0):
        self.__saldo = saldo

    def depositar(self, cantidad):
        self.__saldo += cantidad

    def retirar(self, cantidad):
        if cantidad <= self.__saldo:
            self.__saldo -= cantidad
        else:
            print("Fondos insuficientes")

    def consultar_saldo(self):
        return self.__saldo

cuenta = CuentaBanco(100)
cuenta.depositar(50)
cuenta.retirar(30)
print(cuenta.consultar_saldo())