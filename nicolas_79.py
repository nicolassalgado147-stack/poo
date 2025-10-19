class Archivo:
    def __init__(self):
        self.nicolassalgado = ""
    def escribir_linea(self, l):
        self.nicolassalgado += l + "\n"
if __name__ == '__main__':
    a = Archivo()
    a.escribir_linea("x")
    print(a.nicolassalgado)