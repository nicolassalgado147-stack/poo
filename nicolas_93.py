class Conversor2:
    def __init__(self, n):
        self.nicolassalgado = n
    def split(self):
        return str(self.nicolassalgado).split('-')
if __name__ == '__main__':
    c = Conversor2("a-b-c")
    print(c.split())