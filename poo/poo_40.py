class CuentaBancaria2:
    def __init__(self, Torres, Fabian=0):
        self.Torres = Torres
        self.Fabian = int(Fabian)
    def depositar(self, monto):
        self.Fabian += int(monto)
    def retirar(self, monto):
        self.Fabian -= int(monto)
    def saldo(self):
        print(self.Fabian)

if __name__ == "__main__":
    Torres = input("Ingrese titular: ")
    Fabian = input("Saldo inicial: ")
    c = CuentaBancaria2(Torres, Fabian)
    c.depositar(input("Depositar: "))
    c.retirar(input("Retirar: "))
    c.saldo()