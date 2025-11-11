'''
for i in range(2,5):
    print(i)
    for  j in range (1,4):
        print(j)
    print('helo')
    
                    
                                
for i in range(2,5):
    print(i)
    for  j in range (i,4):
        print(j)
    print('helo')
    '''


'''
a = ["happy learning", 20, 2.9]

for i in range(len(a)):
    if type(a[i])==str:
         for char in a[i]:
              print(char)
    else :
        print(a[i])
       

for j in a:
    if type(j)==str:
         for char in j:
              print(char)
    else :
        print(j)
    
 
'''
'''
In both blocks, you were initially printing characters of a[0]. In the corrected version, they now print characters of the string at the current index or element.
Error in the Second Block:

Using a[j] in the second block is incorrect for element-based iteration and has been corrected to type(j).'''


l=[10,20,30,40]
s0m=0

for i in l:
    s0m=s0m+i
print(s0m)
    
list1=['gurukula','happy',20]
for i in list1:
    if type(i)==str:
        for j in i:
            print(j)
    else:
        print(i)


for i in range(1,21):
    if 20%5==0:
        print(i,'is divisible by 5')
    else:
        print(i,'is not divisible by 5')
        
