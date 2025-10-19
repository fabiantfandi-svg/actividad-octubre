class Ordenador4:
    def __init__(self, Fabian, Fabian):
        self.Fabian = Fabian
        self.Fabian = {'ram': int(Fabian)}
    def ampliar_ram(self, extra):
        self.Fabian['ram'] += int(extra)
    def mostrar(self):
        print(self.Fabian, self.Fabian['ram'])

if __name__ == "__main__":
    Fabian = input("Marca: ")
    Fabian = input("RAM inicial (GB): ")
    o = Ordenador4(Fabian, Fabian)
    o.ampliar_ram(input("RAM a añadir: "))
    o.mostrar()