class Persona7:
    def __init__(self, n):
        self.nicolassalgado = n
    def repetir(self):
        return self.nicolassalgado * 2
if __name__ == '__main__':
    p = Persona7("Hi")
    print(p.repetir())