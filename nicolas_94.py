class Registro6:
    def __init__(self):
        self.nicolassalgado = []
    def ultimo(self):
        return self.nicolassalgado[-1] if self.nicolassalgado else None
if __name__ == '__main__':
    r = Registro6()
    r.nicolassalgado = [1,2,3]
    print(r.ultimo())