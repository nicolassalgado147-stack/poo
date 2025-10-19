class Persona3:
    def __init__(self, n, a):
        self.nicolassalgado = n
        self.edad = a
    def es_mayor(self):
        return self.edad >= 18
if __name__ == '__main__':
    p = Persona3("M",20)
    print(p.es_mayor())