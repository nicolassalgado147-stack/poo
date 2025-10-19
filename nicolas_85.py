class Calculadora3:
    def __init__(self):
        self.nicolassalgado = 0
    def sumar_lista(self, lista):
        for nicolassalgado in lista:
            self.nicolassalgado += nicolassalgado
if __name__ == '__main__':
    c = Calculadora3()
    c.sumar_lista([1,2,3])
    print(c.nicolassalgado)