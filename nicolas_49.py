class Motor:
    def __init__(self):
        self.nicolassalgado = False
    def encender(self):
        self.nicolassalgado = True
    def estado(self):
        return self.nicolassalgado
if __name__ == '__main__':
    m = Motor()
    m.encender()
    print(m.estado())