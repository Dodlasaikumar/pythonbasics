class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def is_passed(self):
        if self.marks >40:
            return True
        else:
            return False
    def pass_print(self):
        if self.is_passed():
            print(f"{self.name} is passed")
        else:
            print(f"{self.name} is failed")
std1=student("sai",68)
std2=student("boby",35)
std1.pass_print()
std2.pass_print()