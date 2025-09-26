class ContadorTexto:
    def __init__(self, texto):
        self.texto = texto

    def contar_palabras(self):
        return len(self.texto.split())

    def contar_caracteres(self):
        return len(self.texto)

    def contar_lineas(self):
        return self.texto.count("\n") + 1

txt = ContadorTexto("Hola mundo\nAprendiendo Python")
print(txt.contar_palabras(), txt.contar_caracteres(), txt.contar_lineas())

