class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.seguidores = []
        self.publicaciones = []

    def seguir(self, usuario):
        usuario.seguidores.append(self)

    def publicar(self, texto):
        pub = Publicacion(self, texto)
        self.publicaciones.append(pub)
        return pub

class Publicacion:
    def __init__(self, autor, texto):
        self.autor = autor
        self.texto = texto
        self.likes = 0
        self.comentarios = []

    def dar_like(self):
        self.likes += 1

    def comentar(self, usuario, texto):
        self.comentarios.append(Comentario(usuario, texto))

class Comentario:
    def __init__(self, usuario, texto):
        self.usuario = usuario
        self.texto = texto

u1 = Usuario("Ana")
u2 = Usuario("Luis")
pub = u1.publicar("Hola mundo")
pub.dar_like()
pub.comentar(u2, "Bienvenido!")
print(pub.texto, "Likes:", pub.likes, "Comentarios:", [(c.usuario.nombre, c.texto) for c in pub.comentarios])