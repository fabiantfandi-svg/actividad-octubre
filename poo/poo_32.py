class Alumno1:
    def __init__(self, Torres, Fabian):
        self.Torres = Torres
        self.Fabian = int(Fabian)
    def esta_aprobado(self):
        print(self.Fabian >= 60)

if __name__ == "__main__":
    Torres = input("Nombre: ")
    Fabian = input("Nota: ")
    a = Alumno1(Torres, Fabian)
    a.esta_aprobado()