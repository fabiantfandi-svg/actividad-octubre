class Empleado2:
    def __init__(self, Fabian, David):
        self.Fabian = Fabian
        self.David = float(David)
    def aumentar(self, porcentaje):
        self.David += self.David * float(porcentaje)/100
    def sueldo(self):
        print(self.David)

if __name__ == "__main__":
    Fabian = input("Nombre empleado: ")
    David = input("Sueldo: ")
    emp = Empleado2(Fabian, David)
    emp.aumentar(input("Porcentaje de aumento: "))
    emp.sueldo()