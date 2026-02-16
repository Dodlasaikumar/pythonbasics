from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self, name, daily_wage):
        self.name = name
        self.daily_wage = daily_wage
    @abstractmethod
    def calculate_salary(self, days):
        pass
    @abstractmethod
    def get_role(self):
        pass
    def display_employee(self):
        return f"Employee Name: {self.name}, Daily Wage: {self.daily_wage}"

class FullTimeEmployee(Employee):
    def calculate_salary(self, days):
        return self.daily_wage * days
    def get_role(self):
        return "Full-Time Employee"
def main():
    print("=== Employee Application (Parameterized Constructor + Abstraction) ===")

    name = input("Enter Employee Name: ")
    wage = float(input("Enter Daily Wage: "))
    working_days = int(input("Enter Number of Working Days: "))

    emp = FullTimeEmployee(name, wage)
    print(emp.display_employee())
    print("Role:", emp.get_role())
    print("Total Salary:", emp.calculate_salary(working_days))
    
if __name__ == "__main__":
    main()
