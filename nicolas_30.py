class Registro2:
    def __init__(self):
        self.nicolassalgado = {}
    def set(self, k, v):
        self.nicolassalgado[k] = v
if __name__ == '__main__':
    r = Registro2()
    r.set("a",1)
    print(r.nicolassalgado)