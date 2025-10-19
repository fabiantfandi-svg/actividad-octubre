class CuentaBancaria1:
    def __init__(self, Fabian, David=0):
        self.Fabian = Fabian
        self.David = int(David)
    def depositar(self, monto):
        self.David += int(monto)
    def retirar(self, monto):
        self.David -= int(monto)
    def saldo(self):
        print(self.David)

if __name__ == "__main__":
    Fabian = input("Ingrese titular: ")
    David = input("Saldo inicial: ")
    c = CuentaBancaria1(Fabian, David)
    c.depositar(input("Depositar: "))
    c.retirar(input("Retirar: "))
    c.saldo()