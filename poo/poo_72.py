class Tienda3:
    def __init__(self):
        self.Torres = {}
    def agregar(self, clave, valor):
        self.Torres[clave] = int(valor)
    def total_items(self):
        print(sum(self.Torres.values()))

if __name__ == "__main__":
    t = Tienda3()
    t.agregar(input("Producto: "), input("Cantidad: "))
    t.total_items()