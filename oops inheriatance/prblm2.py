class Distance:
    def __init__(self, km):
        self.km = km
    def __add__(self, other):
        return Distance(self.km + other.km)
    def __str__(self):
        return f"{self.km} km"
d1 = Distance(50)
d2 = Distance(70)
d3 = d1 + d2
print(d3)
