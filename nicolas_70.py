class Arbol:
    def __init__(self, v, iz=None, dr=None):
        self.nicolassalgado = v
        self.iz = iz
        self.dr = dr
    def hojas(self):
        if not self.iz and not self.dr:
            return 1
        total = 0
        if self.iz:
            total += self.iz.hojas()
        if self.dr:
            total += self.dr.hojas()
        return total
if __name__ == '__main__':
    a = Arbol(1, Arbol(2), Arbol(3))
    print(a.hojas())