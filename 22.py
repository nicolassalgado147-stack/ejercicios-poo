class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

    def permisos(self):
        return "Permisos básicos"

class Administrador(Usuario):
    def permisos(self):
        return "Puede administrar el sistema"

class Cliente(Usuario):
    def permisos(self):
        return "Puede comprar productos"

class Moderador(Usuario):
    def permisos(self):
        return "Puede moderar comentarios"

u1 = Administrador("Ana")
u2 = Cliente("Luis")
print(u1.nombre, u1.permisos())
print(u2.nombre, u2.permisos())
