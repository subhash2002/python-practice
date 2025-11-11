num=5
spaces=0
stars=num
for lines in range(num):
    for sp in range(spaces):
        print(' ',end=' ')
    for st in range(stars):
        if lines==0 or lines+st==num-1 or st==0:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
    spaces+=1
    stars-=1
  
print(30*'*')  
  
num=5
spaces=num-1
stars=1

for lines in range(num):
    for sp in range(spaces):
        print(' ',end=' ')
    for st in range(stars):
        if st==0 or lines==num-1  or st==stars-1:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
    spaces-=1
    stars+=1
            
print(30*'-')  
            
def triangle ():
    num=5
    spaces=num-1
    stars=1
    
    for lines in range(num):
        for sp in range(spaces):
             print(' ',end=' ')
        for st in range(stars):
            if st==0 or lines==num-1 or st==lines*2 :
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print()
        spaces-=1
        stars+=2


def reversetriangle():
    num=5
    spaces=0
    stars=num*2-1
    for lines in range(num):
        for sp in range(spaces):
            print(' ',end=' ')
        for st in range(stars):
            if lines==0 or st==0 or st==stars-1:
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print()
        spaces+=1
        stars-=2
            
            
def mahendrapattrn():
    num=5
    for lines in range(num):
        for col in range(num):
            if lines ==0 or lines==num-1 or lines==col  or lines+col==num-1:
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print()

mahendrapattrn()

def check(num):
    fact=1
    while num!=0:
        fact*=num
        num-=1
    return fact
    
def strong():
    num=145
    dup=num
    res=0
    while num!=0:
        val=num%10
        res+=check(val)
        num//=10
    print(res)


def bin():
    num=13
    res=0
    power=1
    while num!=0:
        rem=num%2
        res+=rem*10
        power=power*10
        num//=2
    print(res)
        



