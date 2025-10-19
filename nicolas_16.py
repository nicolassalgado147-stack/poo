class Registro:
    def __init__(self):
        self.nicolassalgado = []
    def agregar(self, v):
        self.nicolassalgado.append(v)
    def mostrar(self):
        for v in self.nicolassalgado:
            print(v)
if __name__ == '__main__':
    r = Registro()
    r.agregar("x")
    r.agregar("y")
    r.mostrar()