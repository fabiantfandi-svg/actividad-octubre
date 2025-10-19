class Alumno:
    def __init__(self, Fabian, David):
        self.Fabian = Fabian
        self.David = int(David)
    def esta_aprobado(self):
        print(self.David >= 60)

if __name__ == "__main__":
    Fabian = input("Nombre: ")
    David = input("Nota: ")
    a = Alumno(Fabian, David)
    a.esta_aprobado()