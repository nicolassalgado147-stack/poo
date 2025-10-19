class Lector:
    def __init__(self, texto):
        self.nicolassalgado = texto
    def palabras(self):
        return str(self.nicolassalgado).split()
if __name__ == '__main__':
    l = Lector("hola mundo")
    print(l.palabras())