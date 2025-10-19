class Poligono:
    def __init__(self, lados):
        self.nicolassalgado = lados
    def perimetro(self):
        return sum(self.nicolassalgado)
if __name__ == '__main__':
    p = Poligono([1,2,3])
    print(p.perimetro())