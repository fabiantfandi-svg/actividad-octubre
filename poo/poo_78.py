class CuentaBancaria4:
    def __init__(self, Fabian, Fabian=0):
        self.Fabian = Fabian
        self.Fabian = int(Fabian)
    def depositar(self, monto):
        self.Fabian += int(monto)
    def retirar(self, monto):
        self.Fabian -= int(monto)
    def saldo(self):
        print(self.Fabian)

if __name__ == "__main__":
    Fabian = input("Ingrese titular: ")
    Fabian = input("Saldo inicial: ")
    c = CuentaBancaria4(Fabian, Fabian)
    c.depositar(input("Depositar: "))
    c.retirar(input("Retirar: "))
    c.saldo()