class Sensor:
    def __init__(self):
        self.nicolassalgado = []
    def leer(self, v):
        self.nicolassalgado.append(v)
    def ultimo(self):
        return self.nicolassalgado[-1]
if __name__ == '__main__':
    s = Sensor()
    s.leer(10)
    s.leer(20)
    print(s.ultimo())