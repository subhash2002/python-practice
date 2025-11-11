
num=5

for row in range(1,num+1):
    for val in range(row):
        print(row ,end=' ')
    print()

print('break')

for row in range(1,num+1):
    for val in range(row):
        print(1 ,end=' ')
    print()
print('break')

for row in range(1,num+1):
    for val in range(row):
        print(row,end=' ')
    print()
 
print('break')

num=5
for row in range(1,num+1):
    for val in range(1,row+1):
        print(val,end=' ')
    print()
    
    
print('break')
 
num=5
for row in range(num):
    for sp in range(row):
        print(' ',end=' ')
        
    for val in range(1,(num+1)-row):
        print(val,end=' ')
    print()
    
print('break')
  


     
num = 5
spaces = 0

while num > 0:
    val = num  # Reset `val` for each row
    temp_spaces = spaces  # Temporary variable to handle spaces
    while temp_spaces > 0:
        print(' ', end=' ')
        temp_spaces -= 1
    while val > 0:
        print(val, end=' ')
        val -= 1
    print()
    num -= 1
    spaces += 1

  
print('break')


num=5

while num>0:
    
    val=num   
   
    while val>0:
        print(val,end=' ') 
        val-=1
    print()
    num=num-1

print('break')
   
num=5
space=0
while num>0:
    value=num
    temp_spaces=space
    while temp_spaces>0:
          print(' ', end=' ')
          temp_spaces-=1
        
    while value>0:
        print(num,end=' ')
        value=value-1
        
    print()
    num=num-1
    space+=1
   
 
num=5
for row in range(num):
    for val in range(row+1):
        if row%2==0:
            print(1,end=' ')
        else:
            print(2,end=' ')
       
    print()
    
print('beak')

 
num=9
spaces=num//2
values=1

for row in range(num):
    for sp in range(spaces):
        print(' ',end=' ')
    for val in range(1,values+1):
        print(val,end=' ')
    print()
    if row<(num//2):
        spaces-=1
        values=values+2
    else:
        spaces+=1
        values=values-2
    

    

 
 
 
 
 
 
 
 
 
 
 
    
 
 
 
   
'''
num=11
res=0
pos=1

while num>0:
    rem=num%2
    res=res+rem*pos
    pos=pos*10
    num=num//2
print(res)


num=1011
res=0
pos=1

while num>0:
    rem=num%10
    res=rem*pos+res
    pos=pos*2
    num=num//10
print(res)
    
'''