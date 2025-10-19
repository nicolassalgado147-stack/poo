class Auto:
    def __init__(self, marca):
        self.nicolassalgado = marca
    def info(self):
        return "Auto "+str(self.nicolassalgado)
if __name__ == '__main__':
    a = Auto("Toyota")
    print(a.info())