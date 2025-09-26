class Contacto:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

class Agenda:
    def __init__(self):
        self.contactos = []

    def agregar(self, contacto):
        self.contactos.append(contacto)

    def buscar(self, nombre):
        for c in self.contactos:
            if c.nombre == nombre:
                return f"{c.nombre}: {c.telefono}"
        return "No encontrado"

agenda = Agenda()
agenda.agregar(Contacto("Juan", "12345"))
agenda.agregar(Contacto("Ana", "67890"))
print(agenda.buscar("Ana"))