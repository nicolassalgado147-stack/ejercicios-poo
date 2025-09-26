import time

class Semaforo:
    def __init__(self):
        self.estados = [("Rojo", 3), ("Verde", 3), ("Amarillo", 2)]
        self.actual = 0

    def cambiar(self):
        estado, duracion = self.estados[self.actual]
        print(f"Semáforo en {estado} ({duracion} segundos)")
        # simulación
        # time.sleep(duracion)  # se puede usar para real
        self.actual = (self.actual + 1) % len(self.estados)

semaforo = Semaforo()
for _ in range(5):
    semaforo.cambiar()