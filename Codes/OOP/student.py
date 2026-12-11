# {"name": "Mohammad", "age": 30}
# students = [
#     {
#         'name': 'John',
#         'age': 25,
#     },
#     {
#         'name': 'Michael',
#         'age': 26,
#     },
#     {
#         'name': 'Sarah',
#         'age': 24,
#     },
#     {
#         'name': 'Bob',
#         'age': 25,
#     },
# ]
#
# def show_student(student):
#     print(student["name"], student["age"])
#
# for student in students:
#     show_student(student)

# ------------------------------------------------------------

class Student:
    def __init__(self, name, age, score):
        # new_student = {}
        # new_student['name'] = name
        # new_student['age'] = age
        self.name = name
        self.age = age
        self.score = score

    def set_score(self, score):
        self.score = score

    def show_student(self):
        print(self.name, self.age)

john = Student("John", 25, 20)
sarah = Student("Sarah", 24, 95)

# Student.show_student(john)
# Student.show_student(sarah)
john.show_student()
john.set_score(30)
sarah.show_student()
