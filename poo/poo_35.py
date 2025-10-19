class Vehiculo1:
    def __init__(self, Fabian, David):
        self.Fabian = Fabian
        self.David = int(David)
    def avanzar(self, km):
        self.David += int(km)
    def estado(self):
        print(self.David)

if __name__ == "__main__":
    Fabian = input("Modelo: ")
    David = input("Kilometraje inicial: ")
    v = Vehiculo1(Fabian, David)
    v.avanzar(input("Km a avanzar: "))
    v.estado()