class Persona23:
    def __init__(self, n):
        self.nicolassalgado = n
    def swap(self, otra):
        self.nicolassalgado, otra.nicolassalgado = otra.nicolassalgado, self.nicolassalgado
if __name__ == '__main__':
    a = Persona23(1)
    b = Persona23(2)
    a.swap(b)
    print(a.nicolassalgado, b.nicolassalgado)