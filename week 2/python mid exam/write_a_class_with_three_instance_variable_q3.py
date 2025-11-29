
import math


class calculate:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def sum(self):
        return self.a + self.b + self.c

    def factorial(self):
        result = math.factorial(self.b)
        return result


myself = calculate(3, 5, 6)

print("sum:", myself.sum())

print("factorial:", myself.factorial())
