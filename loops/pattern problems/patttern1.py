'''
num=5
for i in range(num):
    print ('*' ,end=' ')

print()

while num>0:
    print('*' ,end=' ')
    num-=1
print()

num=5
val=1
while val<=num:
      print('*' ,end=' ')
      val=val+1
'''

#*****
#*****
#*****

'''
num=5
for row in range(num):
    for  col in range(num):
        print('*' ,end=' ')
    print()



row=num
while row>0:
    col=num
    while col>0:
        print('*' ,end=' ')
        col-=1
    print()
    row-=1
'''


#*
#**
#***
#****

'''

num=5
for row  in range (num):
    for col in range (row):        #there is no range in range(0) .but in the above range(num) has an range and for val 0 it is printing * 
         print('*' ,end=' ')
    print()


num=5
row=1
while row<=num:
    col=row
    while col>0:
        print('*' ,end=' ')
        col-=1
    print()
    row+=1
'''

#*****
#****
#***
#**
#*
num=5
for row in range (num):
    for col in range(num-row):
             print('*' ,end=' ')
    print()
        

row =num
while row>0:
    col=row
    while col>0:
        print('*' ,end=' ')
        col-=1
    print()
    row-=1
        
    






























    
    
    
        
    
        
