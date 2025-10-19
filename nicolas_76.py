class Alumno:
    def __init__(self, n, notas):
        self.nicolassalgado = n
        self.notas = notas
    def promedio(self):
        return sum(self.notas)/len(self.notas)
if __name__ == '__main__':
    a = Alumno("B", [5,7,9])
    print(a.promedio())