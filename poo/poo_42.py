class Estudiante2:
    def __init__(self, Fabian, Fabian):
        self.Fabian = Fabian
        self.Fabian = [float(x) for x in Fabian.split()]
    def promedio(self):
        print(sum(self.Fabian)/len(self.Fabian) if self.Fabian else 0)

if __name__ == "__main__":
    Fabian = input("Nombre: ")
    Fabian = input("Ingresa notas separadas por espacios: ")
    e = Estudiante2(Fabian, Fabian)
    e.promedio()