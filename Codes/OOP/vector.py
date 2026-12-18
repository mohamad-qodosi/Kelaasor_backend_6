class Vector:
    def __init__(self, x, y):
        self._x = x
        self._y = y

    def __add__(self, other):
        return Vector(self._x + other._x, self._y + other._y)

    def __sub__(self, other):
        return self + other * -1

    def __mul__(self, scaler):
        return Vector(self._x * scaler, self._y * scaler)

    def get_magnitude(self):
        return (self._x ** 2 + self._y ** 2) ** 0.5

    def __str__(self):
        return f"({self._x}, {self._y})"

    def __eq__(self, other):
        return self._x == other._x and self._x == other._y

    def __gt__(self, other):
        return self.get_magnitude() > other.get_magnitude()

if __name__ == "__main__":
    v1 = Vector(1, 2)
    v2 = Vector(2, 3)

    print(v1 + v2)
    print(v1 - v2)
    print(v1 * 3)
    print(v1 == v2)
    print(v1 > v2)