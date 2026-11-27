class Matrix:
    """Клас Матриця (варіант 9, табл. 14.1)"""

    def __init__(self, data):
        self.a = [list(row) for row in data]
        self.m = len(self.a)
        self.n = len(self.a[0]) if self.m > 0 else 0

    def print_matrix(self):
        for row in self.a:
            print(" ".join(f"{val:6.2f}" for val in row))

    # 1. Додавання матриць m x n: c_ij = a_ij + b_ij
    def add(self, B):
        if self.m != B.m or self.n != B.n:
            raise ValueError("Розміри матриць для додавання не збігаються!")
        res = [[self.a[i][j] + B.a[i][j] for j in range(self.n)] for i in range(self.m)]
        return Matrix(res)

    # 2. Множення матриці на скаляр alpha: c_ij = alpha * a_ij
    def multiply_scalar(self, alpha):
        res = [[alpha * self.a[i][j] for j in range(self.n)] for i in range(self.m)]
        return Matrix(res)

    # 3. Множення матриці (m x n) на матрицю (n x r) -> (m x r)
    def multiply(self, B):
        if self.n != B.m:
            raise ValueError("Кількість стовпців 1-ї матриці != кількості рядків 2-ї!")
        r = B.n
        res = [
            [sum(self.a[i][j] * B.a[j][k] for j in range(self.n)) for k in range(r)]
            for i in range(self.m)
        ]
        return Matrix(res)

    # 4. Транспонування матриці (m x n) -> (n x m): c_ji = a_ij
    def transpose(self):
        res = [[self.a[i][j] for i in range(self.m)] for j in range(self.n)]
        return Matrix(res)


# Перевірка роботи класу Matrix
A = Matrix([
    [1, 2, 3],
    [4, 5, 6]
])

B = Matrix([
    [6, 5, 4],
    [3, 2, 1]
])

print("Матриця A (2x3):")
A.print_matrix()

print("\nМатриця B (2x3):")
B.print_matrix()

print("\nДодавання A + B:")
A.add(B).print_matrix()

print("\nМноження на скаляр A * 2.5:")
A.multiply_scalar(2.5).print_matrix()

B_T = B.transpose()
print("\nТранспонована матриця B^T (3x2):")
B_T.print_matrix()

print("\nМноження матриць A * B^T (2x2):")
A.multiply(B_T).print_matrix()
