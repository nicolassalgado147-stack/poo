class Persona14:
    def __init__(self, n):
        self.nicolassalgado = n
    def longitud(self):
        return len(self.nicolassalgado)
if __name__ == '__main__':
    p = Persona14("abcd")
    print(p.longitud())