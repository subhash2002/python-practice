print('\n'.join(list(map(lambda val:val*'* ',range(1,6)))))

num=5
print ('\n'.join(list(map(lambda spaces,stars:'  '*spaces+'* '*stars,range(num),range(num,-1,-1)))))

#print(list(map(int,input('enter: ').split())))

from functools import reduce

print(reduce(lambda x,y:x+y,[1,2,3,4,5],5))

class divided(Exception):
    def __init__(self,msg):
        self.msg=msg
    def __str__(self):
        return self.msg
def divide(a,b):
        if a==0 or b==0:
            raise divided('dision error')
        else:
            return a/b
try:
    divide(0,1)
    
except Exception as msg:
    print(msg)


   

print('hello')

class find(Exception):
    def __init__(self,msg):
        self.msg=msg
    def __str__(self):
        return self.msg
class seq():
    def __init__(self,start,end):
        self.start=start
        self.end=end
    def __iter__(self):
        return self
    def __next__(self):
        ele=self.start
        if ele>self.end:
            raise find('no elements')
        self.start+=5
        return ele
try:
    obj=seq(20,55)
    itobj=iter(obj)
    print(itobj)
    while True:
        print(next(itobj))
    
except Exception as msg:
    print(msg)

    
