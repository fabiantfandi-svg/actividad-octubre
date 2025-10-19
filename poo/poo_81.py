class Coche4:
    def __init__(self, Fabian, David):
        self.Fabian = Fabian
        self.David = int(David)
    def acelerar(self):
        self.David += 10
    def frenar(self):
        self.David = max(0, self.David - 10)
    def estado(self):
        print(self.David)

if __name__ == "__main__":
    Fabian = input("Modelo: ")
    David = input("Velocidad inicial (km/h): ")
    c = Coche4(Fabian, David)
    c.acelerar()
    c.frenar()
    c.estado()