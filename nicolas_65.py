class Persona15:
    def __init__(self, n):
        self.nicolassalgado = n
    def inicial(self):
        return str(self.nicolassalgado)[0]
if __name__ == '__main__':
    p = Persona15("Hola")
    print(p.inicial())