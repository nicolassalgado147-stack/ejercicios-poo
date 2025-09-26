class Grupo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.eventos = []

class Evento:
    def __init__(self, titulo, fecha):
        self.titulo = titulo
        self.fecha = fecha

class Mensaje:
    def __init__(self, contenido, remitente):
        self.contenido = contenido
        self.remitente = remitente

class Notificacion:
    def __init__(self, texto, usuario):
        self.texto = texto
        self.usuario = usuario