class Cuenta2:
    def __init__(self, n):
        self.nicolassalgado = n
    def transferir(self, otra, monto):
        self.nicolassalgado -= monto
        otra.nicolassalgado += monto
if __name__ == '__main__':
    a = Cuenta2(100)
    b = Cuenta2(50)
    a.transferir(b, 30)
    print(a.nicolassalgado, b.nicolassalgado)