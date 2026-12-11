from abc import ABC, abstractmethod

class Pet(ABC):
    def __init__(self, name):
        self.name = name

    def call(self):
        return f"Come here {self.name}!"

    @abstractmethod
    def make_sound(self):
        raise NotImplementedError()

class Dog(Pet):
    def __init__(self, name):
        super().__init__(name)

    def make_sound(self):
        return "Woof!"

class Cat(Pet):
    def make_sound(self):
        return "Meow!"

class Chiken(Pet):
    def make_sound(self):
        return "Chick Chick!"