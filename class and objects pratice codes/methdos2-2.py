class Product:
    base_tax_rate=0.20
    def __init__(self,name,base_price):
        self.name=name
        self.base_price=base_price
    def final_price(self):
        final=self.base_price + (self.base_price * Product.base_tax_rate)
        return round(final,2)
    @classmethod
    def change_tax_rate(cls,new_rate):
        cls.change_tax_rate=new_rate
        print(f"Tax rate updated to {new_rate * 100}% for all products")
    @staticmethod
    def is_valid_price(price):
        return price >= 0 and price <= 1000000
    def display(self):
            validity = "Valid" if Product.is_valid_price(self.base_price) else "Invalid"
            print(f"Product: {self.name}")
            print(f"Base Price: ₹{self.base_price} ({validity})")
            print(f"Final Price (with tax): ₹{self.final_price()}")

p1 = Product("Laptop", 60000)
p2 = Product("Smartphone", 35000)
p3 = Product("charger", 1000)
p1.display()
p2.display()
p3.display()

Product.change_tax_rate(0.20)
p1.display()
p2.display()
p3.display()