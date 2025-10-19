class Reloj3:
    def __init__(self, Fabian, Fabian):
        self.Fabian = int(Fabian)
        self.Fabian = int(Fabian)
    def tick(self):
        self.Fabian += 1
        if self.Fabian >= 60:
            self.Fabian = 0
            self.Fabian = (self.Fabian + 1) % 24
    def mostrar(self):
        print(f"{self.Fabian:02d}:{self.Fabian:02d}")

if __name__ == "__main__":
    Fabian = input("Hora (0-23): ")
    Fabian = input("Minutos (0-59): ")
    r = Reloj3(Fabian, Fabian)
    r.tick()
    r.mostrar()