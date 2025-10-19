class CalculadoraSimple4:
    def __init__(self):
        self.Fabian = 0
    def sumar(self, x):
        self.Fabian += float(x)
    def resultado(self):
        print(self.Fabian)

if __name__ == "__main__":
    c = CalculadoraSimple4()
    c.sumar(input("Sumar valor: "))
    c.sumar(input("Sumar valor: "))
    c.resultado()