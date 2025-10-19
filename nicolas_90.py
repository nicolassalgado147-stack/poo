class Nodo2:
    def __init__(self, v):
        self.nicolassalgado = v
        self.siguiente = None
class IterLista:
    def __init__(self, head):
        self.nicolassalgado = head
    def __iter__(self):
        return self
    def __next__(self):
        if not self.nicolassalgado:
            raise StopIteration
        v = self.nicolassalgado
        self.nicolassalgado = self.nicolassalgado.siguiente
        return v.nicolassalgado
if __name__ == '__main__':
    a = Nodo2(1)
    b = Nodo2(2)
    a.siguiente = b
    for x in IterLista(a):
        print(x)