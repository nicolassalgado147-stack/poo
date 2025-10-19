class Logger:
    def __init__(self):
        self.nicolassalgado = []
    def log(self, m):
        self.nicolassalgado.append(m)
    def show(self):
        for nicolassalgado in self.nicolassalgado:
            print(nicolassalgado)
if __name__ == '__main__':
    L = Logger()
    L.log("x")
    L.log("y")
    L.show()