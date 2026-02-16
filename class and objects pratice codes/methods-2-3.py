class Employee:
    minimum_experience=2
    def __init__(self,name,experience,department):
        self.name=name
        self.experience=experience
        self.department=department
    def check_promotion_eligibility(self):
        if self.experience>=Employee.minimum_experience:
            return "Eligible"
        return "Not Eligible"
    @classmethod
    def update_promotion(cls,new_promotion):
        cls.update_promotion=new_promotion
        return new_promotion
    @staticmethod
    def is_valid_department(dept):
        valid_departments=["HR","TECH","ADMIN"]
        return dept in valid_departments
    def display(self):
        dept_valid = "Valid" if Employee.is_valid_department(self.department) else "Invalid"

        print(f"Employee: {self.name}")
        print(f"Department: {self.department} ({dept_valid})")
        print(f"Experience: {self.experience} years")
        print(self.check_promotion_eligibility())

E1=Employee("srilekha",4,"ADMIN")
E2=Employee("naveen",7,"HR")
E3=Employee("saireddy",3,"TECH")
E4=Employee("Ajay",1,"FINANCE")
employee=[E1,E2,E3,E4]
for emp in employee:
    emp.display()
Employee.update_promotion(5)
print("Employee Details After Updating Promotion Criteria:")
for emp in employee:
    emp.display()

