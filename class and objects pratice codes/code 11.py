# Create a class Cvcorp, with one class variable "batch" as python, and
# instances variable as building_name and Road_no, create a method
# which return the building_name variable when the building is in road_no 1 or 2,
# else return Building not found, also when a method "shift" is invoked
# change the variable "batch" to "java" if the road no is 1 and "new python batch"
# if road no is 2, "practice" if any other road
class cvcorp:
    batch="python"
    def _init_(self,building_name,road_no):
        self.building_name=building_name
        self.road_no=road_no
    def roadPrint(self):
        if self.road_no==1 or self.road_no==2:
            return self.building_name
        return "Building not found"
    @classmethod
    def shift1(cls,x):
        cls.batch=x
    def shift(self):
        if self.road_no == 1:
            self.shift1("Java")
        elif self.road_no == 2:
            self.shift1("New Python Batch")
        else:
            self.shift1("Practice")

c1=cvcorp("cake cafe","01")
c2=cvcorp("union bank","2")
l=[c1,c2,c3,c4]
for i in l:
    print(i.batch)
    i.shift()
    print(i.roadPrint())
    print(i.batch)