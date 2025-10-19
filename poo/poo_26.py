class Empleado1:
    def __init__(self, Fabian, Fabian):
        self.Fabian = Fabian
        self.Fabian = float(Fabian)
    def aumentar(self, porcentaje):
        self.Fabian += self.Fabian * float(porcentaje)/100
    def sueldo(self):
        print(self.Fabian)

if __name__ == "__main__":
    Fabian = input("Nombre empleado: ")
    Fabian = input("Sueldo: ")
    emp = Empleado1(Fabian, Fabian)
    emp.aumentar(input("Porcentaje de aumento: "))
    emp.sueldo()