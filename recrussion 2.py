class Student:
    def __init__(self):
        self.name = ""
        self.rollno = 1

    def late(self):
        print(self.name, "is Late")

s1 = Student()
s1.name = "Sai"
s1.late()
