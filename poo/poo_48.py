class Ordenador2:
    def __init__(self, Torres, Fabian):
        self.Torres = Torres
        self.Fabian = {'ram': int(Fabian)}
    def ampliar_ram(self, extra):
        self.Fabian['ram'] += int(extra)
    def mostrar(self):
        print(self.Torres, self.Fabian['ram'])

if __name__ == "__main__":
    Torres = input("Marca: ")
    Fabian = input("RAM inicial (GB): ")
    o = Ordenador2(Torres, Fabian)
    o.ampliar_ram(input("RAM a añadir: "))
    o.mostrar()