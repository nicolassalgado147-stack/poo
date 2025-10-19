class Mapear:
    def __init__(self, fn, lista):
        self.nicolassalgado = (fn, lista)
    def aplicar(self):
        fn,lista = self.nicolassalgado
        return [fn(x) for x in lista]
if __name__ == '__main__':
    m = Mapear(lambda x: x*2, [1,2])
    print(m.aplicar())