class Cola:
    def __init__(self):
        self.nicolassalgado = []
    def enqueue(self, v):
        self.nicolassalgado.insert(0, v)
    def dequeue(self):
        return self.nicolassalgado.pop()
if __name__ == '__main__':
    q = Cola()
    q.enqueue(5)
    q.enqueue(6)
    print(q.dequeue())