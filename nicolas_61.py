class Persona13:
    def __init__(self, n):
        self.nicolassalgado = n
    def doble(self):
        return str(self.nicolassalgado) + str(self.nicolassalgado)
if __name__ == '__main__':
    p = Persona13("Z")
    print(p.doble())