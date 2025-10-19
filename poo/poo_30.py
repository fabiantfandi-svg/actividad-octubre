class Producto1:
    def __init__(self, Fabian, Fabian):
        self.Fabian = Fabian
        self.Fabian = float(Fabian)
    def aplicar_descuento(self, pct):
        self.Fabian -= self.Fabian * float(pct)/100
    def precio(self):
        print(self.Fabian)

if __name__ == "__main__":
    Fabian = input("Nombre producto: ")
    Fabian = input("Precio: ")
    p = Producto1(Fabian, Fabian)
    p.aplicar_descuento(input("Descuento %: "))
    p.precio()