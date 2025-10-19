class Reloj4:
    def __init__(self, Fabian, David):
        self.Fabian = int(Fabian)
        self.David = int(David)
    def tick(self):
        self.David += 1
        if self.David >= 60:
            self.David = 0
            self.Fabian = (self.Fabian + 1) % 24
    def mostrar(self):
        print(f"{self.Fabian:02d}:{self.David:02d}")

if __name__ == "__main__":
    Fabian = input("Hora (0-23): ")
    David = input("Minutos (0-59): ")
    r = Reloj4(Fabian, David)
    r.tick()
    r.mostrar()