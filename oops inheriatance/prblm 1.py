class Animal:
    def make_sound(self):
        print("Some generic sound")
class Dog(Animal):
    def make_sound(self):
        print("Dog says Woof!")
class Cat(Animal):
    def make_sound(self):
        print("Cat says Meow!")
class Cow(Animal):
    def make_sound(self):
        print("Cow says Moo!")
animals = [Dog(), Cat(), Cow()]
for a in animals:
    a.make_sound()
