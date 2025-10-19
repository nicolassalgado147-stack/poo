class Botella:
    def __init__(self, capacidad):
        self.nicolassalgado = capacidad
    def llenar(self, v):
        self.nicolassalgado = min(self.nicolassalgado, v)
if __name__ == '__main__':
    b = Botella(10)
    b.llenar(5)
    print(b.nicolassalgado)