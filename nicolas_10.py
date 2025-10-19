class Rectangulo:
    def __init__(self, w, h):
        self.nicolassalgado = (w,h)
    def area(self):
        w,h = self.nicolassalgado
        return w*h
if __name__ == '__main__':
    r = Rectangulo(3,4)
    print(r.area())