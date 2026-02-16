class Vehicle:
    def __init__(self, brand, wheels):
        self.brand = brand
        self.wheels = wheels
class Car(Vehicle):
    def __init__(self, brand, wheels, fuel):
        super().__init__(brand, wheels)
        self.fuel = fuel
    def show(self):
        print(f"{self.brand} car runs on {self.fuel} and has {self.wheels} wheels.")
c = Car("Tata", 4, "Petrol")
c.show()
