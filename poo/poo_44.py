class Libro2:
    def __init__(self, Torres, Fabian):
        self.Torres = Torres
        self.Fabian = int(Fabian)
    def prestamo(self):
        if self.Fabian > 0:
            self.Fabian -= 1
    def devolver(self):
        self.Fabian += 1
    def disponibles(self):
        print(self.Fabian)

if __name__ == "__main__":
    Torres = input("Título: ")
    Fabian = input("Cantidad ejemplares: ")
    l = Libro2(Torres, Fabian)
    l.prestamo()
    l.devolver()
    l.disponibles()