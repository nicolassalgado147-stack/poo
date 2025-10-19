class Persona10:
    def __init__(self, n):
        self.nicolassalgado = n
    def __len__(self):
        return len(str(self.nicolassalgado))
if __name__ == '__main__':
    p = Persona10("abcd")
    print(len(p))