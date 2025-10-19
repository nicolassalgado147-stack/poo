class Persona5:
    def __init__(self, n):
        self.nicolassalgado = n
    def cambiar(self, n):
        self.nicolassalgado = n
if __name__ == '__main__':
    p = Persona5("A")
    p.cambiar("B")
    print(p.nicolassalgado)