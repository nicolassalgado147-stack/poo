class ArchivoSim:
    def __init__(self):
        self.nicolassalgado = ""
    def escribir(self, t):
        self.nicolassalgado += t
if __name__ == '__main__':
    a = ArchivoSim()
    a.escribir("hola")
    print(a.nicolassalgado)