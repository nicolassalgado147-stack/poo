class Cache:
    def __init__(self):
        self.nicolassalgado = {}
    def obtener(self, k, fabrica):
        if k not in self.nicolassalgado:
            self.nicolassalgado[k] = fabrica()
        return self.nicolassalgado[k]
if __name__ == '__main__':
    cache = Cache()
    print(cache.obtener("x", lambda: 5))