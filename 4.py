class ListaTareas:
    def __init__(self):
        self.tareas = []

    def agregar(self, tarea):
        self.tareas.append({"tarea": tarea, "completada": False})

    def eliminar(self, tarea):
        self.tareas = [t for t in self.tareas if t["tarea"] != tarea]

    def completar(self, tarea):
        for t in self.tareas:
            if t["tarea"] == tarea:
                t["completada"] = True

    def mostrar(self):
        return self.tareas

lista = ListaTareas()
lista.agregar("Estudiar Python")
lista.completar("Estudiar Python")
print(lista.mostrar())
