class Coordenada:
    def __init__(self, n):
        self.nicolassalgado = n
    def distancia(self, otra):
        x1,y1 = self.nicolassalgado
        x2,y2 = otra.nicolassalgado
        return ((x1-x2)**2 + (y1-y2)**2)**0.5
if __name__ == '__main__':
    a = Coordenada((0,0))
    b = Coordenada((3,4))
    print(a.distancia(b))