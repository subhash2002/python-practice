num1=10
num2=20
num1,num2=num2,num1

print(num1,num2)

fact=[]

for i in range(2,(num1//2)+1):
    if num1 %i==0:
        fact.append(i)
print(fact)

def factorial(num,fact=1):
    if num==0:
        return 1
    return num* factorial(num-1)
print(factorial(5))

def shift(list1):
    size=len(list1)
    right=-1
    
    for i in range(size//2+1):
        list1[i],list1[right]=list1[right],list1[i]
        right-=1
    print(list1)
shift([1,2,3,4,5])

def occurance(list1):
    res={}
    for i in range(len(list1)):
        ele1=list1[i]
        count=0
        for ele2 in list1:
            if ele1==ele2:
                count+=1
        if ele1 not in res:
            res.setdefault(ele1,count)
    print(res)
occurance([1,2,3,5,1,1])

    
    
    
    