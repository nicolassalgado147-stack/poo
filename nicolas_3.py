class Punto:
    def __init__(self, x, y):
        self.nicolassalgado = (x, y)
    def mover(self, dx, dy):
        x,y = self.nicolassalgado
        self.nicolassalgado = (x+dx, y+dy)
if __name__ == '__main__':
    p = Punto(1,2)
    p.mover(3,4)
    print(p.nicolassalgado)