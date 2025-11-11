
'''
num=15


if num>1:
    for i  in range(2,num):
        if num % i ==0:
             print(' not a prime')
             break
            
    else :
         print('prime a prime')
else :
     print('not a prime')
        
         
             
        
    
num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i != 0:  # If num is NOT divisible by i
            continue      # Keep checking
        else:
            print("Not a prime")  # If num is divisible by any i
            break
    else:
        print("Prime")
else:
    print("Not a prime")
    
 '''


'''
num=17
fcount=0
if num>1:
    for i in range(2,num):
        if num % i ==0:
            fcount=fcount+1
    if fcount>=1:
        print('not a prime')
    else:
        print('prime')
else:
    print('prime')




num = int(input("Enter a number: "))

# Prime numbers are greater than 1
if num > 1:
    i = 2
    is_prime = True
    while i <= num // 2:
        if num % i == 0:
            is_prime = False
            break
        i += 1
    if is_prime:
        print("Prime")
    else:
        print("Not a prime")
else:
    print("Not a prime")
    '''



'''
num=17
fcount=0
i=2
while num>i:
    if num%i==0:
           print('not a prime')
           break
    i=i+1

else:
     print('prime')

'''     
       
'''
composite number
'''
        
'''
num=17
fcount=0
if num>3:
    for i in range(1,num+1):
        if num % i==0:
            fcount+=1
if fcount>2:
    print('cn')
else:
    print('not cn')
    
        
num=27
fcount=0
if num>3:
    for i in range(1,num+1):
        if num%i==0:
            fcount+=1
    if fcount>2:
        print('cn')
    else:
        print('not cn')
else:
    print('not cn')

'''    


'''num=135
dup=num
ans=0
power=1

while num>0:
    r=num%10
    ans+=r**power
    num=num//10
    power+=1
if ans==dup:
    print('yes')
else:
    print('no')
        
          
'''


'''
armstorng number
'''


'''

num=153
dup=num
ans=0
power=len(str(num))
while num>0:
    r=num%10
    ans += r**power
    num=num//10
if ans==dup:
    print('armstorng')
else:
    print('not armstorng')


   
num=12

for i in range(2,num//2+1):
    if num%i==0:
        print('not a prime')
        break
else:
    print('prime')
    
  '''

a=0
while a<=5:
    if a==3:
        break
    else:
        print(a)
    a=a+1
print('program terminated')
