class Vehiculo4:
    def __init__(self, Torres, Fabian):
        self.Torres = Torres
        self.Fabian = int(Fabian)
    def avanzar(self, km):
        self.Fabian += int(km)
    def estado(self):
        print(self.Fabian)

if __name__ == "__main__":
    Torres = input("Modelo: ")
    Fabian = input("Kilometraje inicial: ")
    v = Vehiculo4(Torres, Fabian)
    v.avanzar(input("Km a avanzar: "))
    v.estado()