class Vector:
    def __init__(self, lista):
        self.nicolassalgado = lista
    def suma(self):
        s = 0
        for nicolassalgado in self.nicolassalgado:
            s += nicolassalgado
        return s
if __name__ == '__main__':
    v = Vector([1,2,3])
    print(v.suma())