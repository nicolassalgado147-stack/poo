class Registro5:
    def __init__(self):
        self.nicolassalgado = {}
    def keys(self):
        return list(self.nicolassalgado.keys())
if __name__ == '__main__':
    r = Registro5()
    r.nicolassalgado = {'a':1}
    print(r.keys())