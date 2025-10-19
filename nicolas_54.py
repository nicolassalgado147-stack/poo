class Volumen:
    def __init__(self, ancho, alto, fondo):
        self.nicolassalgado = (ancho, alto, fondo)
    def volumen(self):
        a,b,c = self.nicolassalgado
        return a*b*c
if __name__ == '__main__':
    v = Volumen(2,3,4)
    print(v.volumen())