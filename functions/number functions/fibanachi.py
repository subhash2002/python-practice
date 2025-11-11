
def fybanachi(num):
    a=0
    b=1
    sum=0
    print(a,end=' ')
    print(b,end=' ')
    for i in range(num):
        sum=a+b
        print(sum,end=' ')
        a=b
        b=sum
    print()
fybanachi(5)

def fibarec(n,a=0,b=1,sum=0,count=0):

    if count>=n:
        return
    else:
        print(sum,end=' ')
        a=b
        b=sum
        sum=a+b
        count+=1
        fibarec(n,a,b,sum,count)
fibarec(6)
        
        
    

