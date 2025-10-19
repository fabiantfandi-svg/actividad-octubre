class Tienda1:
    def __init__(self):
        self.Fabian = {}
    def agregar(self, clave, valor):
        self.Fabian[clave] = int(valor)
    def total_items(self):
        print(sum(self.Fabian.values()))

if __name__ == "__main__":
    t = Tienda1()
    t.agregar(input("Producto: "), input("Cantidad: "))
    t.total_items()