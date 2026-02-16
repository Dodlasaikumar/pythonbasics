
class mathops:
    @staticmethod
    def is_even(num):
        if num% 2 == 0:
            return True
        else:
            return False
print(mathops.is_even(100))
obj1=mathops()
print(obj1.is_even(13))
