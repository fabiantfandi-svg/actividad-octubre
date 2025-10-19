class Agenda1:
    def __init__(self):
        self.Fabian = {}
    def agregar(self, clave, valor):
        self.Fabian[clave] = valor
    def buscar(self, clave):
        print(self.Fabian.get(clave))

if __name__ == "__main__":
    a = Agenda1()
    clave = input("Nombre a guardar: ")
    valor = input("Teléfono: ")
    a.agregar(clave, valor)
    a.buscar(input("Buscar nombre: "))