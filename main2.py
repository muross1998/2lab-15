from math import exp


class Function:
    """Клас Function для варіанта 9 (i = 9)"""

    def __init__(self, x, i=9):
        self.x = float(x)  # атрибут дійсного типу x
        self.i = int(i)    # атрибут цілого типу i

    def f(self):
        return (self.i * self.x) / (2.5 * self.i + self.x / self.i) + (exp(self.x)) ** (self.i + 1)


# Створення об'єктів класу Function для x = -1, 0, 1
a = Function(-1)
b = Function(0)
c = Function(1)

print("f(-1) =", a.f())
print("f(0)  =", b.f())
print("f(1)  =", c.f())
