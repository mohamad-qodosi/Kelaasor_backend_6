class Student:
    number_of_students = 0

    def __init__(self, name):
        self._name = name
        Student.number_of_students += 1
        self._id = Student.number_of_students
        self._scores = []

    def add_score(self, score):
        self._scores.append(score)

    def get_average_score(self):
        return round(sum(self._scores) / len(self._scores), 2)

    def __str__(self):
        return self._name + " (" + str(self._id) + ")"


if __name__ == '__main__':
    student = Student("Mohammad")
    print(student)