class Producto2:
    def __init__(self, n, p):
        self.nicolassalgado = n
        self.precio = p
    def subir_precio(self, x):
        self.precio += x
if __name__ == '__main__':
    pr = Producto2("x", 50)
    pr.subir_precio(10)
    print(pr.precio)