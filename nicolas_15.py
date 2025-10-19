class Empleado:
    def __init__(self, n, s):
        self.nicolassalgado = n
        self.sueldo = s
    def aumentar(self, porcentaje):
        self.sueldo = self.sueldo * (1+porcentaje/100)
if __name__ == '__main__':
    e = Empleado("Juan",1000)
    e.aumentar(10)
    print(e.sueldo)