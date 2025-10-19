class Calculadora2:
    def __init__(self):
        self.nicolassalgado = 1
    def multiplicar(self, v):
        self.nicolassalgado *= v
if __name__ == '__main__':
    c = Calculadora2()
    c.multiplicar(3)
    print(c.nicolassalgado)