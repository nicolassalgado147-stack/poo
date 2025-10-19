class Data:
    def __init__(self, **kwargs):
        self.nicolassalgado = kwargs
    def get(self, k):
        return self.nicolassalgado.get(k)
if __name__ == '__main__':
    d = Data(a=1)
    print(d.get('a'))