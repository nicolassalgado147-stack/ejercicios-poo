class ElementoSistema:
    def __init__(self, nombre):
        self.nombre = nombre

class Archivo(ElementoSistema):
    def __init__(self, nombre, contenido=""):
        super().__init__(nombre)
        self.contenido = contenido

    def mostrar(self):
        return f"Archivo: {self.nombre}, Contenido: {self.contenido}"

class Carpeta(ElementoSistema):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.elementos = []

    def agregar(self, elemento):
        self.elementos.append(elemento)

    def mostrar(self):
        return f"Carpeta: {self.nombre}, Contiene: {[e.nombre for e in self.elementos]}"

archivo1 = Archivo("documento.txt", "Hola mundo")
archivo2 = Archivo("notas.txt", "Python POO")
carpeta = Carpeta("Mis Documentos")
carpeta.agregar(archivo1)
carpeta.agregar(archivo2)
print(archivo1.mostrar())
print(carpeta.mostrar())