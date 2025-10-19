class Libro:
    def __init__(self, titulo, paginas):
        self.nicolassalgado = titulo
        self.paginas = paginas
    def descripcion(self):
        return f"{self.nicolassalgado} - {self.paginas}p"
if __name__ == '__main__':
    l = Libro("Cuento", 120)
    print(l.descripcion())