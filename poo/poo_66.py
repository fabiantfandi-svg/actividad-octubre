class Punto3:
    def __init__(self, Fabian, Fabian):
        self.Fabian = float(Fabian)
        self.Fabian = float(Fabian)
    def desplazar(self, dx, dy):
        self.Fabian += float(dx)
        self.Fabian += float(dy)
    def mostrar(self):
        print((self.Fabian, self.Fabian))

if __name__ == "__main__":
    Fabian = input("x: ")
    Fabian = input("y: ")
    p = Punto3(Fabian, Fabian)
    p.desplazar(input("dx: "), input("dy: "))
    p.mostrar()