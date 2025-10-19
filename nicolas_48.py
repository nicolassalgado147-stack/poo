class Temporizador:
    def __init__(self, n):
        self.nicolassalgado = n
    def tick(self):
        self.nicolassalgado -= 1
        return self.nicolassalgado
if __name__ == '__main__':
    t = Temporizador(3)
    print(t.tick())