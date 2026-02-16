from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length * self.breadth
    def perimeter(self):
        return 2*(self.length + self.breadth)
def main():
        print("=== Rectangle Program Using Abstract Class ===")

length=float(input("Enter the length : "))
breadth=float(input("Enter the breadth : "))
r=Rectangle(length,breadth)
print(r.area())
print(r.perimeter())

if __name__ == "__main__":
    main()



