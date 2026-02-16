class Student:
    total_students = 0

    def __init__(self, name):
        self.name = name
        Student.total_students += 1

s1 = Student("naveen")
s2 = Student("wesly")
print("Total students:", Student.total_students)
