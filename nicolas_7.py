class Fibonacci:
    def __init__(self, n):
        self.nicolassalgado = n
    def generar(self):
        a,b = 0,1
        lista = []
        for _ in range(self.nicolassalgado):
            lista.append(a)
            a,b = b,a+b
        self.nicolassalgado = lista
if __name__ == '__main__':
    f = Fibonacci(6)
    f.generar()
    print(f.nicolassalgado)