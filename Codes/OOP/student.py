class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def get_average_score(self):
        return round(sum(self.scores) / len(self.scores), 2)

    def show(self):
        print(self.name, self.get_average_score())

student_list = [
    Student("Nastaran"),
    Student("Saman"),
]

student_list[0].add_score(20)
student_list[0].add_score(18)
student_list[0].add_score(16)

student_list[1].add_score(19)
student_list[1].add_score(12)
student_list[1].add_score(20)

for student in student_list:
    student.show()

