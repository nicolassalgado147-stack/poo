class Cache2:
    def __init__(self):
        self.nicolassalgado = {}
    def set(self, k, v):
        self.nicolassalgado[k] = v
    def get(self, k):
        return self.nicolassalgado.get(k)
if __name__ == '__main__':
    c = Cache2()
    c.set('a',1)
    print(c.get('a'))