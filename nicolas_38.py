class Persona6:
    def __init__(self, n):
        self.nicolassalgado = n
    def saludo(self, otro):
        return f"{self.nicolassalgado} saluda a {otro.nicolassalgado}"
if __name__ == '__main__':
    a = Persona6("X")
    b = Persona6("Y")
    print(a.saludo(b))