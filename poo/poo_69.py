class CuentaAhorro3:
    def __init__(self, Fabian, David=0):
        self.Fabian = Fabian
        self.David = float(David)
    def interes(self, pct):
        self.David += self.David * float(pct)/100
    def mostrar(self):
        print(self.David)

if __name__ == "__main__":
    Fabian = input("Titular: ")
    David = input("Saldo: ")
    c = CuentaAhorro3(Fabian, David)
    c.interes(input("Interés %: "))
    c.mostrar()