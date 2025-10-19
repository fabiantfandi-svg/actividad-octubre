class Libro4:
    def __init__(self, Fabian, Fabian):
        self.Fabian = Fabian
        self.Fabian = int(Fabian)
    def prestamo(self):
        if self.Fabian > 0:
            self.Fabian -= 1
    def devolver(self):
        self.Fabian += 1
    def disponibles(self):
        print(self.Fabian)

if __name__ == "__main__":
    Fabian = input("Título: ")
    Fabian = input("Cantidad ejemplares: ")
    l = Libro4(Fabian, Fabian)
    l.prestamo()
    l.devolver()
    l.disponibles()