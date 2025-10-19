class Persona21:
    def __init__(self, n):
        self.nicolassalgado = n
    def repetir_lista(self):
        return [self.nicolassalgado for _ in range(3)]
if __name__ == '__main__':
    p = Persona21("x")
    print(p.repetir_lista())