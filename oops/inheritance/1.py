class v1:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        self.exp=int(input('enter exp: '))
        self.display(self.exp)
    def display(self,exp):
        
        print(self.name,self.age,exp)
class v2(v1):
    def __init__(self,name,age,role):
        super().__init__(name,age)
        self.role=role
    def display(self):
        v1.display(self.exp)
        print(self.role)


#obj1=v1('subhash',21)

class one :
    loc='madra'
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def printt(self):
        print(self.loc)
        
class two(one):
    def __init__(self,name,age):
        super().__init__(name,age)
        one.loc='bangalore'
        self.loc=one.loc
        print(self.loc,self.name)

obj=two('hasirama',20)
two.loc='chennai'
#print(two.loc,obj.loc,one.loc)

