class Banco:
    def __init__(self):
        self.nicolassalgado = {}
    def abrir(self, nombre, saldo):
        self.nicolassalgado[nombre] = saldo
    def saldo(self, nombre):
        return self.nicolassalgado.get(nombre,0)
if __name__ == '__main__':
    b = Banco()
    b.abrir("Ana",100)
    print(b.saldo("Ana"))