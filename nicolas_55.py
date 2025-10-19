class Persona11:
    def __init__(self, n):
        self.nicolassalgado = n
    def capitalized(self):
        return str(self.nicolassalgado).capitalize()
if __name__ == '__main__':
    p = Persona11("carlos")
    print(p.capitalized())