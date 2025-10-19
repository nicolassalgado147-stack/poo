class Contador2:
    def __init__(self):
        self.nicolassalgado = 0
    @classmethod
    def desde(cls, v):
        obj = cls()
        obj.nicolassalgado = v
        return obj
if __name__ == '__main__':
    c = Contador2.desde(5)
    print(c.nicolassalgado)