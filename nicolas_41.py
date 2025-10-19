class Registro3:
    def __init__(self):
        self.nicolassalgado = set()
    def agregar(self, v):
        self.nicolassalgado.add(v)
if __name__ == '__main__':
    r = Registro3()
    r.agregar(1)
    r.agregar(1)
    print(len(r.nicolassalgado))