class Persona18:
    def __init__(self, n):
        self.nicolassalgado = n
    def invertir(self):
        return str(self.nicolassalgado)[::-1]
if __name__ == '__main__':
    p = Persona18("abc")
    print(p.invertir())