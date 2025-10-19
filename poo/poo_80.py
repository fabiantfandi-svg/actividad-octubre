class Estudiante4:
    def __init__(self, Torres, Fabian):
        self.Torres = Torres
        self.Fabian = [float(x) for x in Fabian.split()]
    def promedio(self):
        print(sum(self.Fabian)/len(self.Fabian) if self.Fabian else 0)

if __name__ == "__main__":
    Torres = input("Nombre: ")
    Fabian = input("Ingresa notas separadas por espacios: ")
    e = Estudiante4(Torres, Fabian)
    e.promedio()