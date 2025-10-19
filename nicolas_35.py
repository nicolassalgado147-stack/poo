class Multiplicador:
    def __init__(self, n):
        self.nicolassalgado = n
    def __mul__(self, other):
        return self.nicolassalgado * other
if __name__ == '__main__':
    m = Multiplicador(3)
    print(m * 4)