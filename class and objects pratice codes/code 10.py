from typing import dataclass_transform
class Student:
    passing_marks=40
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def result(self):
        if self.marks>=self.passing_marks:
            print("Student has passed")
        else:
            print("Student has failed")
    @classmethod
    def update(cls,new_marks):
        cls.passing_marks=new_marks
    @staticmethod
    def grade_category(grade):
        if grade >= 90:
            print("Grade is A")
        elif grade >= 80:
            print("Grade is B")
        else:
            print("Grade is C")
for i in range(3):
    name=input("Enter student name:")
    marks=int(input("Enter student marks:"))
    student=Student(name,marks)
    student.result()
    student.grade_category(student.marks)