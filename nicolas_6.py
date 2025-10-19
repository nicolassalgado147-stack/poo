class Reverso:
    def __init__(self, n):
        self.nicolassalgado = n
    def invertir(self):
        self.nicolassalgado = self.nicolassalgado[::-1]
if __name__ == '__main__':
    r = Reverso("hola")
    r.invertir()
    print(r.nicolassalgado)