class Pila:
    def __init__(self):
        self.nicolassalgado = []
    def push(self, v):
        self.nicolassalgado.append(v)
    def pop(self):
        return self.nicolassalgado.pop()
if __name__ == '__main__':
    s = Pila()
    s.push(1)
    s.push(2)
    print(s.pop())