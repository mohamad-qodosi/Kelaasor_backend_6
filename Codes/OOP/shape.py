from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def get_area(self):
        pass

    @abstractmethod
    def get_perimeter(self):
        pass


class Parallelogram(Shape): # Motevazi-al-azla
    def __init__(self, a, b, h):
        self.a = a
        self.b = b
        self.h = h

    def get_area(self):
        return self.h * self.b

    def get_perimeter(self):
        return (self.a + self.b) * 2


p = Parallelogram(3, 5, 2)
print(p.get_area())
print(p.get_perimeter())


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return (self.width + self.height) * 2

    def print(self):
        print(f"Rectangle ({self.width} x {self.height})")


class Square(Rectangle):
    def __init__(self, side_length):
        super().__init__(height=side_length, width=side_length)

    def print(self):
        print(f"Square ({self.width} x {self.height})")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def get_area(self):
        return self.radius ** 2 * 3.1415926

    def get_perimeter(self):
        return 2 * 3.1415926 * self.radius

s1 = Square(5)
print(s1.get_area())
print(s1.get_perimeter())
s1.print()