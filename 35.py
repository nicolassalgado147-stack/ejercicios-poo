class Candidato:
    def __init__(self, nombre):
        self.nombre = nombre
        self.votos = 0

class Votante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.ha_votado = False

class Eleccion:
    def __init__(self):
        self.candidatos = []

    def agregar_candidato(self, candidato):
        self.candidatos.append(candidato)

    def votar(self, votante, candidato):
        if not votante.ha_votado:
            candidato.votos += 1
            votante.ha_votado = True