from abc import ABC, abstractmethod
class Items(ABC):
    @abstractmethod
    def get_summary(self):
        pass

class Books(Items):
    catlog="gen"
    def __init__(self,t,md,f):
        self.title=t
        self.__metadata=md
        self.flag=f
    def get_summary(self):
        return super().get_summary()
    @property
    def meta(self):
        return copy.deepcopy(self.__metadata)
    @meta.setter
    def meta(self,new_meta):
        self.__metadata=new_meta
    @classmethod
    def up_catlog(cls,cat):
        cls.catlog=cat
    @staticmethod
    def price(discount=0):
        pass
    def __str__(self):
        return f"{self.title} :{self.__metadata}"
    def __repr__(self):
        return f"{self.title}"
    def validator(self):
        for key,values in self.__metadata:
            pass
b1=Books("Life-Changing Nonfiction Staples",{"A":1,"b":2},2)
print(b1)
print(repr(b1))
b1.up_catlog("Fantasy")






