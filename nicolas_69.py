class Empleado2:
    def __init__(self, n, s):
        self.nicolassalgado = n
        self.sueldo = s
    def pagar(self):
        return self.sueldo
if __name__ == '__main__':
    e = Empleado2("Ana", 200)
    print(e.pagar())