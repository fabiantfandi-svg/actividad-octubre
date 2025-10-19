class CuentaAhorro2:
    def __init__(self, Fabian, Fabian=0):
        self.Fabian = Fabian
        self.Fabian = float(Fabian)
    def interes(self, pct):
        self.Fabian += self.Fabian * float(pct)/100
    def mostrar(self):
        print(self.Fabian)

if __name__ == "__main__":
    Fabian = input("Titular: ")
    Fabian = input("Saldo: ")
    c = CuentaAhorro2(Fabian, Fabian)
    c.interes(input("Interés %: "))
    c.mostrar()