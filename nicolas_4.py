class Animal:
    def __init__(self, n):
        self.nicolassalgado = n
    def hablar(self):
        return str(self.nicolassalgado)
class Perro(Animal):
    def hablar(self):
        return str(self.nicolassalgado) + " dice guau"
if __name__ == '__main__':
    d = Perro("Rex")
    print(d.hablar())