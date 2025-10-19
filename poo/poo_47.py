class Punto2:
    def __init__(self, Fabian, David):
        self.Fabian = float(Fabian)
        self.David = float(David)
    def desplazar(self, dx, dy):
        self.Fabian += float(dx)
        self.David += float(dy)
    def mostrar(self):
        print((self.Fabian, self.David))

if __name__ == "__main__":
    Fabian = input("x: ")
    David = input("y: ")
    p = Punto2(Fabian, David)
    p.desplazar(input("dx: "), input("dy: "))
    p.mostrar()