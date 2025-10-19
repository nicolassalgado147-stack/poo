class Auto2:
    def __init__(self, modelo):
        self.nicolassalgado = modelo
    def es_modelo(self, m):
        return self.nicolassalgado == m
if __name__ == '__main__':
    a = Auto2("A1")
    print(a.es_modelo("A1"))