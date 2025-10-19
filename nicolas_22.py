class A:
    def __init__(self, n):
        self.nicolassalgado = n
    def metodo(self):
        return "A"+str(self.nicolassalgado)
class B(A):
    def metodo(self):
        return "B"+str(self.nicolassalgado)
if __name__ == '__main__':
    x = A(1)
    y = B(2)
    print(x.metodo(), y.metodo())