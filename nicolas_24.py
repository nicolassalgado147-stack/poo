class Cuenta:
    def __init__(self, n):
        self.nicolassalgado = n
    def __eq__(self, other):
        return self.nicolassalgado == other.nicolassalgado
if __name__ == '__main__':
    a = Cuenta(5)
    b = Cuenta(5)
    print(a==b)