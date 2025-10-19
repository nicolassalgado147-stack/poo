class Persona17:
    def __init__(self, n):
        self.nicolassalgado = n
    def nombre(self):
        return str(self.nicolassalgado).title()
if __name__ == '__main__':
    p = Persona17("ana maria")
    print(p.nombre())