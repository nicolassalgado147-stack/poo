class Calculadora:
    def __init__(self):
        self.nicolassalgado = 0
    def sumar(self, v):
        self.nicolassalgado += v
    def resultado(self):
        return self.nicolassalgado
if __name__ == '__main__':
    calc = Calculadora()
    calc.sumar(10)
    print(calc.resultado())