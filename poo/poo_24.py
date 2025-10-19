class Coche1:
    def __init__(self, Torres, Fabian):
        self.Torres = Torres
        self.Fabian = int(Fabian)
    def acelerar(self):
        self.Fabian += 10
    def frenar(self):
        self.Fabian = max(0, self.Fabian - 10)
    def estado(self):
        print(self.Fabian)

if __name__ == "__main__":
    Torres = input("Modelo: ")
    Fabian = input("Velocidad inicial (km/h): ")
    c = Coche1(Torres, Fabian)
    c.acelerar()
    c.frenar()
    c.estado()