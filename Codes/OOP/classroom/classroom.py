from student import Student

class Classroom:
    def __init__(self, name, topic):
        self._name = name
        self._topic = topic
        self._student = []

    def add_student(self, student):
        self._student.append(student)

    def __str__(self):
        output = f"Classroom {self._name} with topic {self._topic} with {len(self)} students"
        for student in self._student:
            output += f"\n - {student}"
        return output

    def __len__(self):
        return len(self._student)

    def __add__(self, other):
        new_classroom = Classroom(
            self._name + "-" + other._name,
            self._topic + "-" + other._topic
        )
        new_classroom._student = self._student + other._student
        return new_classroom

    def __getitem__(self, index):
        return self._student[index]

if __name__ == "__main__":
    classroom1 = Classroom("My Classroom1", "Programming1")

    afsaneh = Student("Afsaneh")
    classroom1.add_student(afsaneh)
    print(classroom1)

    sara = Student("Sara")
    mohammad = Student("Mohammad")
    ali = Student("Ali")

    classroom2 = Classroom("My Classroom2", "Programming2")
    classroom2.add_student(sara)
    classroom2.add_student(mohammad)
    classroom2.add_student(ali)

    print(classroom2)
    print(classroom2[1])

    print(classroom1 + classroom2)

    for student in classroom2:
        print(student)