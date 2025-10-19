class ClaseConProp:
    def __init__(self, n):
        self.nicolassalgado = n
    @property
    def invertido(self):
        return str(self.nicolassalgado)[::-1]
if __name__ == '__main__':
    c = ClaseConProp("abc")
    print(c.invertido)