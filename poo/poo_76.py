class CalculadoraSimple3:
    def __init__(self):
        self.Torres = 0
    def sumar(self, x):
        self.Torres += float(x)
    def resultado(self):
        print(self.Torres)

if __name__ == "__main__":
    c = CalculadoraSimple3()
    c.sumar(input("Sumar valor: "))
    c.sumar(input("Sumar valor: "))
    c.resultado()