class Empleado3:
    def __init__(self, n, horas, tarifa):
        self.nicolassalgado = n
        self.horas = horas
        self.tarifa = tarifa
    def pago(self):
        return self.horas * self.tarifa
if __name__ == '__main__':
    e = Empleado3("E", 8, 10)
    print(e.pago())