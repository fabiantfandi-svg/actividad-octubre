class Reloj1:
    def __init__(self, Torres, Fabian):
        self.Torres = int(Torres)
        self.Fabian = int(Fabian)
    def tick(self):
        self.Fabian += 1
        if self.Fabian >= 60:
            self.Fabian = 0
            self.Torres = (self.Torres + 1) % 24
    def mostrar(self):
        print(f"{self.Torres:02d}:{self.Fabian:02d}")

if __name__ == "__main__":
    Torres = input("Hora (0-23): ")
    Fabian = input("Minutos (0-59): ")
    r = Reloj1(Torres, Fabian)
    r.tick()
    r.mostrar()