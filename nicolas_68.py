class Factory:
    def __init__(self):
        self.nicolassalgado = []
    def crear(self, v):
        obj = type('X', (), {'nicolassalgado': v})()
        self.nicolassalgado.append(obj)
        return obj
if __name__ == '__main__':
    f = Factory()
    o = f.crear(5)
    print(o.nicolassalgado)