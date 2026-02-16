class Cvcorp:
    batch="python"
    def __init__(self,building_name,road_no):
        self.building_name=building_name
        self.road_no=road_no
    def road(self):
        if self.road_no==1 or self.road_no==2:
            return self.building_name
        return "not found"



c1=Cvcorp("cake cafe",2)
c2=Cvcorp("python building",2,)
c3=Cvcorp("main building",1)
c4=Cvcorp("labs",3 )
l=[c1,c2,c3,c4]
for i in l:
    print(i.batch)
    i.shift()
    print(i.batch)