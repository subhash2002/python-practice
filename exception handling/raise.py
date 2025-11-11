try:
    x = 1 / 0
except ZeroDivisionError as e:
    print("Handling error:", e)
    #raise  # Re-raises the same exception
try :
   try:
        x = 1 / 0
   except ZeroDivisionError as e:
        print("Handling error:", e)
        raise Exception('this is an error')
except Exception as msg:
    print('outer exception ',msg)
    
    
class holiday(Exception):
    def __init__(self, spam):
        self.spam=spam
    def __str__(self):
        return self.spam
try:
    raise holiday('error happened')
except Exception as msg:
    print(msg)
    

def factorial(num,fact=1):
    yield 1
    fact*=1
    yield fact
    fact*=2
    yield fact
    fact*=3
    yield fact
    fact*=4
    yield fact
    fact*=5
    yield fact
genobj=factorial(5)
print(next(genobj))
print(next(genobj))
print(next(genobj))
print(next(genobj))
print(next(genobj))
print(next(genobj))

    
    
    
    

arr1=[0,0,0,0]

def find1(arr1):
    if len(arr1)>3:
        for  i in range(len(arr1)):
            
            leftsum=0
            rightsum=0
            for l in range(i):
                leftsum+=arr1[l]
            for r in range(i+1,len(arr1)):
                rightsum+=arr1[r]
            if leftsum==rightsum:
                return arr1[i]
        return None
    return None


def find2(arr1):
    if len(arr1)>3:
        index=1
        while index<len(arr1)-1:
            leftp=0
            rightp=len(arr1)-1
            leftsum=0
            rightsum=0
            while leftp<index:
                leftsum+=arr1[leftp]
                leftp+=1
            while rightp>index:
                rightsum+=arr1[rightp]
                rightp-=1
            if leftsum==rightsum:
                return arr1[index]
            index+=1
        return None
    return None

        
                
                
        
    
            
        

            
        