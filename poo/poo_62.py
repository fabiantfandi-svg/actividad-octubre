class Coche3:
    def __init__(self, Fabian, Fabian):
        self.Fabian = Fabian
        self.Fabian = int(Fabian)
    def acelerar(self):
        self.Fabian += 10
    def frenar(self):
        self.Fabian = max(0, self.Fabian - 10)
    def estado(self):
        print(self.Fabian)

if __name__ == "__main__":
    Fabian = input("Modelo: ")
    Fabian = input("Velocidad inicial (km/h): ")
    c = Coche3(Fabian, Fabian)
    c.acelerar()
    c.frenar()
    c.estado()