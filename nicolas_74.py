class Temporada:
    def __init__(self, meses):
        self.nicolassalgado = meses
    def primer_mes(self):
        return self.nicolassalgado[0]
if __name__ == '__main__':
    t = Temporada(['ene','feb'])
    print(t.primer_mes())