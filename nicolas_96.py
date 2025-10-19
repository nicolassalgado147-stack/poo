class Generador:
    def __init__(self, n):
        self.nicolassalgado = n
    def gen(self):
        for nicolassalgado in range(self.nicolassalgado):
            yield nicolassalgado
if __name__ == '__main__':
    g = Generador(3)
    for x in g.gen():
        print(x)