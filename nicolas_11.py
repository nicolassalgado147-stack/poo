class Circulo:
    def __init__(self, r):
        self.nicolassalgado = r
    def area(self):
        import math
        return math.pi * self.nicolassalgado**2
if __name__ == '__main__':
    c = Circulo(2)
    print(round(c.area(),2))