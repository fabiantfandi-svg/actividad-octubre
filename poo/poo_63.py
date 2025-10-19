class Libro3:
    def __init__(self, Fabian, David):
        self.Fabian = Fabian
        self.David = int(David)
    def prestamo(self):
        if self.David > 0:
            self.David -= 1
    def devolver(self):
        self.David += 1
    def disponibles(self):
        print(self.David)

if __name__ == "__main__":
    Fabian = input("Título: ")
    David = input("Cantidad ejemplares: ")
    l = Libro3(Fabian, David)
    l.prestamo()
    l.devolver()
    l.disponibles()