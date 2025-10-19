class Caja:
    def __init__(self):
        self.nicolassalgado = []
    def agregar(self, v):
        self.nicolassalgado.insert(0, v)
    def sacar(self):
        return self.nicolassalgado.pop(0)
if __name__ == '__main__':
    c = Caja()
    c.agregar(1)
    c.agregar(2)
    print(c.sacar())