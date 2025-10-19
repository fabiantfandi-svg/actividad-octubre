class Agenda4:
    def __init__(self):
        self.Torres = {}
    def agregar(self, clave, valor):
        self.Torres[clave] = valor
    def buscar(self, clave):
        print(self.Torres.get(clave))

if __name__ == "__main__":
    a = Agenda4()
    clave = input("Nombre a guardar: ")
    valor = input("Teléfono: ")
    a.agregar(clave, valor)
    a.buscar(input("Buscar nombre: "))