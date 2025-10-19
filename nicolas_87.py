class Cuenta3:
    def __init__(self, n):
        self.nicolassalgado = n
    def dividir(self, d):
        if d==0:
            return None
        return self.nicolassalgado / d
if __name__ == '__main__':
    c = Cuenta3(10)
    print(c.dividir(2))