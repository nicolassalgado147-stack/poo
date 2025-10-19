class Persona2:
    def __init__(self, n):
        self.nicolassalgado = n
    def __str__(self):
        return str(self.nicolassalgado)
if __name__ == '__main__':
    p = Persona2("Luis")
    print(p)