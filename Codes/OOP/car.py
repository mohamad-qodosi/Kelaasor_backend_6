class Car:
    def __init__(self, color, speed):
        self.color = color
        self.speed = speed

    def print(self):
        print(f"My car's color is {self.color} and it can go {self.speed}Km/h!")

car1 = Car('red', 100)
car2 = Car('blue', 120)

car1.print()
car2.print()
