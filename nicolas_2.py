class Contador:
    def __init__(self):
        self.nicolassalgado = 0
    def incrementar(self):
        self.nicolassalgado += 1
        return self.nicolassalgado
if __name__ == '__main__':
    c = Contador()
    for _ in range(3):
        print(c.incrementar())