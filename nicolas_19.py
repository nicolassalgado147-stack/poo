class Matriz:
    def __init__(self, filas, cols):
        self.nicolassalgado = [[0]*cols for _ in range(filas)]
    def set(self, i,j,v):
        self.nicolassalgado[i][j] = v
if __name__ == '__main__':
    m = Matriz(2,2)
    m.set(0,1,5)
    print(m.nicolassalgado)