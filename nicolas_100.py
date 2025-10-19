class Nodo3:
    def __init__(self, v):
        self.nicolassalgado = v
class ListaSimple:
    def __init__(self):
        self.nicolassalgado = []
    def append(self, v):
        self.nicolassalgado.append(v)
if __name__ == '__main__':
    L = ListaSimple()
    L.append(1)
    print(L.nicolassalgado)