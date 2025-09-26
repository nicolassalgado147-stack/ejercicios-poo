class Personaje:
    def __init__(self, nombre, vida=100, ataque=10):
        self.nombre = nombre
        self.vida = vida
        self.ataque = ataque
        self.exp = 0

    def atacar(self, enemigo):
        enemigo.vida -= self.ataque
        self.exp += 10
        return f"{self.nombre} atacó a {enemigo.nombre}"

class Habilidad:
    def __init__(self, nombre, poder):
        self.nombre = nombre
        self.poder = poder

class Item:
    def __init__(self, nombre, efecto):
        self.nombre = nombre
        self.efecto = efecto

    def usar(self, personaje):
        personaje.vida += self.efecto

p1 = Personaje("Héroe")
p2 = Personaje("Orco", 80, 8)
print(p1.atacar(p2), "Vida Orco:", p2.vida, "Exp Héroe:", p1.exp)