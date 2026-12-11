class Rectangle:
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
        super().__init__(side_length, side_length)

    def print(self):
        print(f"Square ({self.width} x {self.height})")

class Circle:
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