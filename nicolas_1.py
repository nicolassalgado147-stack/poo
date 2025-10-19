class Persona:
    def __init__(self, n):
        self.nicolassalgado = n
    def saludar(self):
        return "Hola " + str(self.nicolassalgado)
if __name__ == '__main__':
    p = Persona("Ana")
    print(p.saludar())