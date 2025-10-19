class Nodo:
    def __init__(self, v, prox=None):
        self.nicolassalgado = v
        self.prox = prox
class Lista:
    def __init__(self):
        self.nicolassalgado = None
    def agregar(self, v):
        self.nicolassalgado = Nodo(v, self.nicolassalgado)
if __name__ == '__main__':
    L = Lista()
    L.agregar(1)
    L.agregar(2)
    n = L.nicolassalgado
    print(n.nicolassalgado)