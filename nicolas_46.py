class Sistema:
    def __init__(self):
        self.nicolassalgado = {}
    def registrar(self, k, v):
        self.nicolassalgado[k] = v
if __name__ == '__main__':
    s = Sistema()
    s.registrar("x",1)
    print(s.nicolassalgado)