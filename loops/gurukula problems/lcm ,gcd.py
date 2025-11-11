def compute_lcm(x,y):
    if x>y:
        lcm=x
    else:
        lcm=y

    while True:
         if lcm%x==0 and lcm%y==0:
             break
         
         else:
             lcm+=1
    return(lcm)

    

n1=int(input('enter a number '))
n2=int(input('enter a number '))
result=compute_lcm(n1,n2)
print(result)


#gcd    
        
num1=12
num2=15
n3=max(num1,num2)
print(n3)

if num1>num2:
    gcd=num2
else:
    gcd=num1
while True:
    if num1%gcd==0 and num2%gcd==0:
        print(gcd)
        break
    gcd-=1
    


#lcm with less iteratins


n1=40
n2=3

if n1>n2:
    lcm=n1
    val=lcm
else:
    lcm=n2
    val=lcm
while  True:
    if lcm%n1==0 and lcm%n2==0:
        print(lcm)
        break
    lcm=lcm+val



num1=12
num2=17


if num1>num2:
    gcd=21
   
else:
    gcd=num1
for i in range(1,gcd+1):
    if num1 %gcd==0 and num2 % gcd==0:
        print(gcd)
        break
    gcd-=1
        
    
    
















    
        
