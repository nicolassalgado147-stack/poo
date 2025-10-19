class Temperaturas:
    def __init__(self, lista):
        self.nicolassalgado = lista
    def promedio(self):
        return sum(self.nicolassalgado)/len(self.nicolassalgado)
if __name__ == '__main__':
    t = Temperaturas([10,20,30])
    print(t.promedio())