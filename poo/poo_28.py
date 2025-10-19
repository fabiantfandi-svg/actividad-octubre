class Punto1:
    def __init__(self, Torres, Fabian):
        self.Torres = float(Torres)
        self.Fabian = float(Fabian)
    def desplazar(self, dx, dy):
        self.Torres += float(dx)
        self.Fabian += float(dy)
    def mostrar(self):
        print((self.Torres, self.Fabian))

if __name__ == "__main__":
    Torres = input("x: ")
    Fabian = input("y: ")
    p = Punto1(Torres, Fabian)
    p.desplazar(input("dx: "), input("dy: "))
    p.mostrar()