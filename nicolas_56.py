class Mat:
    def __init__(self, n):
        self.nicolassalgado = n
    def transponer(self):
        self.nicolassalgado = list(zip(*self.nicolassalgado))
if __name__ == '__main__':
    m = Mat([[1,2],[3,4]])
    m.transponer()
    print(m.nicolassalgado)