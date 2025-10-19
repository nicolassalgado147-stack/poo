class Conversor:
    def __init__(self, n):
        self.nicolassalgado = n
    def a_lista(self):
        return list(self.nicolassalgado)
if __name__ == '__main__':
    c = Conversor("abc")
    print(c.a_lista())