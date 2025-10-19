class Serializer:
    def __init__(self, obj):
        self.nicolassalgado = obj
    def to_str(self):
        return str(self.nicolassalgado)
if __name__ == '__main__':
    s = Serializer([1,2])
    print(s.to_str())