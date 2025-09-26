class Calculadora:
    def sumar(self, a, b): return a + b
    def restar(self, a, b): return a - b
    def multiplicar(self, a, b): return a * b
    def dividir(self, a, b): 
        return "Error: división por cero" if b == 0 else a / b

calc = Calculadora()
print(calc.sumar(5, 3))
print(calc.dividir(10, 0))