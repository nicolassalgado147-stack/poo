class Persona20:
    def __init__(self, n):
        self.nicolassalgado = n
    def contains_a(self):
        return 'a' in str(self.nicolassalgado)
if __name__ == '__main__':
    p = Persona20("ana")
    print(p.contains_a())