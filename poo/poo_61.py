class Estudiante3:
    def __init__(self, Fabian, David):
        self.Fabian = Fabian
        self.David = [float(x) for x in David.split()]
    def promedio(self):
        print(sum(self.David)/len(self.David) if self.David else 0)

if __name__ == "__main__":
    Fabian = input("Nombre: ")
    David = input("Ingresa notas separadas por espacios: ")
    e = Estudiante3(Fabian, David)
    e.promedio()