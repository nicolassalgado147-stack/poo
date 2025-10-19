class Persona4:
    def __init__(self, n):
        self.nicolassalgado = n
    @property
    def nombre(self):
        return self.nicolassalgado.upper()
if __name__ == '__main__':
    p = Persona4("ana")
    print(p.nombre)