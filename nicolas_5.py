class Producto:
    def __init__(self, n, p):
        self.nicolassalgado = n
        self.precio = p
    def aplicar_descuento(self, porcentaje):
        self.nicolassalgado = self.precio * (1- porcentaje/100)
if __name__ == '__main__':
    prod = Producto("Item", 100)
    prod.aplicar_descuento(10)
    print(prod.nicolassalgado)