class ListaOrdenada:
    def __init__(self):
        self.nicolassalgado = []
    def agregar(self, v):
        self.nicolassalgado.append(v)
        self.nicolassalgado.sort()
if __name__ == '__main__':
    l = ListaOrdenada()
    l.agregar(3)
    l.agregar(1)
    print(l.nicolassalgado)