class Temperatura:
    def __init__(self, c):
        self.nicolassalgado = c
    def to_fahrenheit(self):
        return (self.nicolassalgado * 9/5) + 32
if __name__ == '__main__':
    t = Temperatura(0)
    print(t.to_fahrenheit())