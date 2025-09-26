class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.playlists = []

class Contenido:
    def __init__(self, titulo, genero):
        self.titulo = titulo
        self.genero = genero

class Playlist:
    def __init__(self, nombre):
        self.nombre = nombre
        self.contenidos = []

# Ejemplo
u = Usuario("Ana")
p = Playlist("Favoritos")
p.contenidos.append(Contenido("Pelicula X", "Acción"))
u.playlists.append(p)
print(f"{u.nombre} tiene {len(u.playlists)} playlist")
