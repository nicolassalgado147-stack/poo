class Persona22:
    def __init__(self, n):
        self.nicolassalgado = n
    def to_upper(self):
        self.nicolassalgado = str(self.nicolassalgado).upper()
if __name__ == '__main__':
    p = Persona22("x")
    p.to_upper()
    print(p.nicolassalgado)