class Proyecto:
    def __init__(self, titulo):
        self.titulo = titulo
        self.propuestas = []

class Propuesta:
    def __init__(self, freelancer, monto):
        self.freelancer = freelancer
        self.monto = monto

# Ejemplo
proyecto = Proyecto("Desarrollo Web")
propuesta = Propuesta("Juan", 500)
proyecto.propuestas.append(propuesta)
print("Propuestas:", [(p.freelancer, p.monto) for p in proyecto.propuestas])
