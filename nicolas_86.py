class Persona19:
    def __init__(self, n):
        self.nicolassalgado = n
    def reemplazar_vocales(self):
        self.nicolassalgado = ''.join(['*' if ch in 'aeiou' else ch for ch in self.nicolassalgado])
if __name__ == '__main__':
    p = Persona19("hola")
    p.reemplazar_vocales()
    print(p.nicolassalgado)