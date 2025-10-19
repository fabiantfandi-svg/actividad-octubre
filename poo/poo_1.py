class Persona:
    def __init__(self, Fabian, David):
        self.Fabian = Fabian
        self.David = David
    def mostrar(self):
        print(self.Fabian, self.David)

if __name__ == "__main__":
    Fabian = input("Ingresa nombre: ")
    David = input("Ingresa apellido: ")
    p = Persona(Fabian, David)
    p.mostrar()