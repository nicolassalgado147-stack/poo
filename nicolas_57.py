class Registro4:
    def __init__(self):
        self.nicolassalgado = []
    def eliminar(self, v):
        self.nicolassalgado = [x for x in self.nicolassalgado if x!=v]
if __name__ == '__main__':
    r = Registro4()
    r.nicolassalgado = [1,2,1]
    r.eliminar(1)
    print(r.nicolassalgado)