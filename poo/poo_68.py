class Producto3:
    def __init__(self, Torres, Fabian):
        self.Torres = Torres
        self.Fabian = float(Fabian)
    def aplicar_descuento(self, pct):
        self.Fabian -= self.Fabian * float(pct)/100
    def precio(self):
        print(self.Fabian)

if __name__ == "__main__":
    Torres = input("Nombre producto: ")
    Fabian = input("Precio: ")
    p = Producto3(Torres, Fabian)
    p.aplicar_descuento(input("Descuento %: "))
    p.precio()