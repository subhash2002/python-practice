s='we are the developers'
print(s[0::])
print(s[-1::])
print(s[0::])
v=slice(0,5)
print(s[v])



num1=34
num2=17

gcd=min(num1,num2)

while gcd>0:
    if num1%gcd==0 and num2%gcd==0:
        print(gcd)
        break
    gcd-=1
    
    
num=9
space=num//2
values=1
for row in range(num):
    for sp in range(space):
        print(' ',end=' ')
        
    for val in range(1,values+1):
        print(val,end=' ')
    print()
    if row<num//2:
        space-=1
        values+=2
    else:
        space+=1
        values-=2
        
        
num=9
space=num//2
values=1
for row in range(num):
    for sp in range(space):
        print(' ',end=' ')
    for val in range(values):
        print('*',end=' ')
    print()
    if row<num//2:
        space-=1
        values+=2
    else:
        space+=1
        values-=2

        