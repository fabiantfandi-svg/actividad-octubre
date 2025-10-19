class Persona5:
    def __init__(self, Torres, Fabian):
        self.Torres = Torres
        self.Fabian = Fabian
    def mostrar(self):
        print(self.Torres, self.Fabian)

if __name__ == "__main__":
    Torres = input("Ingresa nombre: ")
    Fabian = input("Ingresa apellido: ")
    p = Persona5(Torres, Fabian)
    p.mostrar()