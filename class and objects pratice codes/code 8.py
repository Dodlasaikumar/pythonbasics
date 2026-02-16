# Q8. Create a class Course with:
# •	class variable total_students
# •	instance variable student_name
# •	instance method enroll() → increments total_students
# •	class method show_total(cls) → prints total students
# •	static method is_eligible(age) → returns True if age
class Course:
    total_students=0
    def __init__(self,student_name):
        self.student_name=student_name
    def enroll(self):
        Course.total_students+=1
        return self.total_students
    @classmethod
    def show_total(cls,total):
        cls.total_students=total
        return cls.total_students
    @staticmethod
    def is_eligible(age):
       if age>=18:
           return True
       else:
           return False
std1=Course("ajay")
std2=Course("manoj")
E1=Course.show_total_students
