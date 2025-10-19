class Vehiculo2:
    def __init__(self, Fabian, Fabian):
        self.Fabian = Fabian
        self.Fabian = int(Fabian)
    def avanzar(self, km):
        self.Fabian += int(km)
    def estado(self):
        print(self.Fabian)

if __name__ == "__main__":
    Fabian = input("Modelo: ")
    Fabian = input("Kilometraje inicial: ")
    v = Vehiculo2(Fabian, Fabian)
    v.avanzar(input("Km a avanzar: "))
    v.estado()