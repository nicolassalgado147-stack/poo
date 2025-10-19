class Reloj:
    def __init__(self, t):
        self.nicolassalgado = t
    def avanzar(self):
        self.nicolassalgado += 1
if __name__ == '__main__':
    r = Reloj(0)
    r.avanzar()
    print(r.nicolassalgado)