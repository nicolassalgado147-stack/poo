class Multiples:
    def __init__(self, n):
        self.nicolassalgado = n
    def iter(self):
        for nicolassalgado in self.nicolassalgado:
            yield nicolassalgado
if __name__ == '__main__':
    m = Multiples([1,2,3])
    for x in m.iter():
        print(x)