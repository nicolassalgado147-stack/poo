class Persona9:
    def __init__(self, n):
        self.nicolassalgado = n
    def sufijo(self):
        return str(self.nicolassalgado)[-1]
if __name__ == '__main__':
    p = Persona9("Ana")
    print(p.sufijo())