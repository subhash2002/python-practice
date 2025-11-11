num=5
star=num


for row in range(num):
    for sp in range(row):
        print('',end=' ')
    for st in range(num-row):
        print ('*',end=' ')
    print()
    star-=1





num=5
star=1
space=num


for row in range(num):
    for sp in range(space-1):
        print(' ',end=' ')
    for st in range(star):
        print ('*',end=' ')
    print()
    star+=1
    space-=1


print('break')


num=5
space=1
star=num

for row in range(num):
    for space in range(row):
         print(' ',end=' ')
    for st in range(star):
        print ('*',end=' ')
    print()
    star-=1



print('break')

num=3
space=num
star=1

for row in range(num):
    for sp in range(space-1):
         print (' ',end=' ')
   
    for st in range(star):
        print ('*',end=' ')
    print()
    star+=2
    space-=1

print('break')
num=3

star=num*2

for row in range(num):
    for sp in range(row):
         print (' ',end=' ')
   
    for st in range(star-1):
        print ('*',end=' ')
    print()
    star-=2




print('break')
num=7
space=num//2

star=1

for row in range(num):
    for sp in range(space):
         print (' ',end=' ')
   
    for st in range(star):
        print ('*',end=' ')
    print()

    if row<num//2:
        star+=2
        space-=1
    else:
        space+=1
        star-=2
        
        



    
    
        
    
        
    
    

