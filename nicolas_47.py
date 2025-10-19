class Persona8:
    def __init__(self, n):
        self.nicolassalgado = n
    def mayus(self):
        return str(self.nicolassalgado).upper()
if __name__ == '__main__':
    p = Persona8("hola")
    print(p.mayus())