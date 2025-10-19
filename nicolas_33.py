class Utiles:
    def __init__(self, lista):
        self.nicolassalgado = lista
    def duplicar(self):
        return [nicolassalgado*2 for nicolassalgado in self.nicolassalgado]
if __name__ == '__main__':
    u = Utiles([1,2,3])
    print(u.duplicar())