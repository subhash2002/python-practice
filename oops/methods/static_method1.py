class s1():
    num=12
    def __init__(self,age):
        self.age=age
    @staticmethod
    def sas(a,c):
        s1.num=a
        print(a+c)
    def change(self):
        print(self.num)
ojb1=s1(23)
ojb1.sas(2,3)
ojb1.change()

ojb2=s1(340)

ojb2.change()      



class Example:
    def __init__(self, name,age):
        self.name = name  # Instance attribute
        self.age=age

    @classmethod
    def create_with_default(cls,age):
        # Custom initialization logic
        return cls("Default Name",age)

# Using the factory method
obj = Example.create_with_default(23)
print(obj.name,obj.age)  # Output: Default Name

onm=Example('subhash',45)
print(onm.name,onm.age)

onm2=onm.create_with_default(34)
print(onm2.name,onm2.age)
