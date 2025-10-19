class Persona12:
    def __init__(self, n):
        self.nicolassalgado = n
    def saludo(self):
        return f"Hola {self.nicolassalgado}"
if __name__ == '__main__':
    p = Persona12("L")
    print(p.saludo())