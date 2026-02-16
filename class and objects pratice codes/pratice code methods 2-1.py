class Student:
    total_students = 0
    passing_mark = 40
    def __init__(self, name, marks):
        self.name=name
        self.marks = marks
        Student.total_students += 1
    def has_passed(self):
        if self.marks >= Student.passing_mark:
            return "has passed "
        else:
            return "has failed "
    @classmethod
    def curve_marks(cls, students_list, percentage):
        for student in students_list:
            increase = student.marks * (percentage / 100)
            student.marks = min(student.marks + increase, 100)
        print(f"All students' marks increased by {percentage}%")

    @staticmethod
    def get_grade(marks):
        if marks >= 90:
            return "A"
        elif marks >= 80:
            return "B"
        elif marks >= 70:
            return "C"
        elif marks >= 60:
            return "D"
        elif marks >= 40:
            return "E"
        else:
            return "F"

    def display(self):
        print(f"Name: {self.name}, Marks: {self.marks}, Grade: {Student.get_grade(self.marks)}")

s1 = Student("saireddy", 57)
s2 = Student("manoj", 98)
s3 = Student("naveen reddy", 32)
students = [s1, s2, s3]
for s in students:
    s.display()
    print(s.has_passed())
    print("Total students:", Student.total_students)
    Student.curve_marks(students, 10)
    for s in students:
        s.display()
        
