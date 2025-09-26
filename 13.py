class Temperatura:
    def __init__(self, celsius=0):
        self.celsius = celsius

    def a_fahrenheit(self):
        return (self.celsius * 9/5) + 32

    def a_kelvin(self):
        return self.celsius + 273.15

    @staticmethod
    def de_fahrenheit(f):
        return (f - 32) * 5/9

    @staticmethod
    def de_kelvin(k):
        return k - 273.15

temp = Temperatura(25)
print(temp.a_fahrenheit(), temp.a_kelvin())
print(Temperatura.de_fahrenheit(77), Temperatura.de_kelvin(300))

