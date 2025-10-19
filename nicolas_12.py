class Contenedor:
    def __init__(self, n):
        self.nicolassalgado = list(n)
    def __len__(self):
        return len(self.nicolassalgado)
if __name__ == '__main__':
    c = Contenedor([1,2,3])
    print(len(c))