class Ordenador1:
    def __init__(self, Fabian, David):
        self.Fabian = Fabian
        self.David = {'ram': int(David)}
    def ampliar_ram(self, extra):
        self.David['ram'] += int(extra)
    def mostrar(self):
        print(self.Fabian, self.David['ram'])

if __name__ == "__main__":
    Fabian = input("Marca: ")
    David = input("RAM inicial (GB): ")
    o = Ordenador1(Fabian, David)
    o.ampliar_ram(input("RAM a añadir: "))
    o.mostrar()