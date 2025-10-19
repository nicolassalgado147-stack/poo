class Operador:
    def __init__(self, n):
        self.nicolassalgado = n
    def __add__(self, other):
        return self.nicolassalgado + other.nicolassalgado
if __name__ == '__main__':
    a = Operador(2)
    b = Operador(3)
    print(a + b)