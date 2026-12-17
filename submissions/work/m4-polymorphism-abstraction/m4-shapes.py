import math
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):
        return f"{type(self).__name__}: area {self.area():.2f}".rstrip('0').rstrip('.') + f", perimeter {self.perimeter():.2f}".rstrip('0').rstrip('.')


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

    def perimeter(self):
        return 2 * math.pi * self.r


class Rectangle(Shape):
    def __init__(self, l, w):
        self.l = l
        self.w = w

    def area(self):
        return self.l * self.w

    def perimeter(self):
        return 2 * (self.l + self.w)


def total_area(shapes):
    return sum(s.area() for s in shapes)


shapes = [Circle(2), Rectangle(3, 4)]

for s in shapes:
    print(s.describe())

print(round(total_area(shapes), 2))