# Q10. Create a class Student with:
# •	class variable passing_marks = 40
# •	instance attributes name, marks
# •	instance method result() → prints pass/fail using class variable
# •	class method update_passing_marks(cls, new_marks)
# •	static method grade_category(marks) → returns "A", "B", "C" based on score ranges
class Student:
    passing_marks=40
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def result(self):
        if self.marks>=Student.passing_marks:
            return "pass"
        else:
            return "fail"
    @classmethod
    def update_passing_marks(cls,new_marks):
        cls.passing_marks=cls.new_marks
        return cls.new_marks
    @staticmethod
    def grade_category(grade):
        if grade>90:
            return 'A'
        elif grade>80:
            return 'B'
        elif grade>70:
            return 'C'
        else:
            return 'f'
std1=Student('ajay',120)
std2=Student("boby",34)
print(std1.name,std1.marks)
print(std2.name,std2.marks)
print(std1.result())
print(std2.result())
print(std1.grade_category('A'))




