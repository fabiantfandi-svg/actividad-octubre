class Producto2:
    def __init__(self, Fabian, David):
        self.Fabian = Fabian
        self.David = float(David)
    def aplicar_descuento(self, pct):
        self.David -= self.David * float(pct)/100
    def precio(self):
        print(self.David)

if __name__ == "__main__":
    Fabian = input("Nombre producto: ")
    David = input("Precio: ")
    p = Producto2(Fabian, David)
    p.aplicar_descuento(input("Descuento %: "))
    p.precio()