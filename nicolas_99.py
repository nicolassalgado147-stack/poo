class Calculadora4:
    def __init__(self):
        self.nicolassalgado = 0
    def sumar(self, *args):
        for nicolassalgado in args:
            self.nicolassalgado += nicolassalgado
if __name__ == '__main__':
    c = Calculadora4()
    c.sumar(1,2,3)
    print(c.nicolassalgado)