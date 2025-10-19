class IteradorSimple:
    def __init__(self, n):
        self.nicolassalgado = 0
        self.limite = n
    def __iter__(self):
        return self
    def __next__(self):
        if self.nicolassalgado < self.limite:
            v = self.nicolassalgado
            self.nicolassalgado += 1
            return v
        raise StopIteration
if __name__ == '__main__':
    it = IteradorSimple(3)
    for x in it:
        print(x)