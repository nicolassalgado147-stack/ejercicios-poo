class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            return f"{self.titulo} ha sido prestado."
        return f"{self.titulo} no está disponible."

    def devolver(self):
        self.disponible = True
        return f"{self.titulo} ha sido devuelto."

libro = Libro("Cien años de soledad", "García Márquez", "12345")
print(libro.prestar())
print(libro.devolver())