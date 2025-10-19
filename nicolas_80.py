class Randomizador:
    def __init__(self):
        import random
        self.nicolassalgado = random.randint(1,10)
if __name__ == '__main__':
    r = Randomizador()
    print(r.nicolassalgado)