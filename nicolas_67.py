class Persona16:
    def __init__(self, n):
        self.nicolassalgado = n
    def reemplazar(self, a, b):
        self.nicolassalgado = str(self.nicolassalgado).replace(a,b)
if __name__ == '__main__':
    p = Persona16("aaab")
    p.reemplazar("a","x")
    print(p.nicolassalgado)