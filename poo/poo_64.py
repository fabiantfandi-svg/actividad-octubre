class Empleado3:
    def __init__(self, Torres, Fabian):
        self.Torres = Torres
        self.Fabian = float(Fabian)
    def aumentar(self, porcentaje):
        self.Fabian += self.Fabian * float(porcentaje)/100
    def sueldo(self):
        print(self.Fabian)

if __name__ == "__main__":
    Torres = input("Nombre empleado: ")
    Fabian = input("Sueldo: ")
    emp = Empleado3(Torres, Fabian)
    emp.aumentar(input("Porcentaje de aumento: "))
    emp.sueldo()