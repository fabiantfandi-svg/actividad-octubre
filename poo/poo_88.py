class CuentaAhorro4:
    def __init__(self, Torres, Fabian=0):
        self.Torres = Torres
        self.Fabian = float(Fabian)
    def interes(self, pct):
        self.Fabian += self.Fabian * float(pct)/100
    def mostrar(self):
        print(self.Fabian)

if __name__ == "__main__":
    Torres = input("Titular: ")
    Fabian = input("Saldo: ")
    c = CuentaAhorro4(Torres, Fabian)
    c.interes(input("Interés %: "))
    c.mostrar()