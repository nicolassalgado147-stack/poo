class Fecha:
    def __init__(self, dia, mes, anio):
        self.nicolassalgado = (dia, mes, anio)
    def es_antes(self, otra):
        return self.nicolassalgado < otra.nicolassalgado
if __name__ == '__main__':
    f1 = Fecha(1,1,2020)
    f2 = Fecha(2,1,2020)
    print(f1.es_antes(f2))