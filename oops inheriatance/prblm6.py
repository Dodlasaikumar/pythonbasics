class Employee:
    def show(self):
        print("Employee working")
class Manager(Employee):
    def show(self):
        print("Manager managing team")
m = Manager()
m.show()
