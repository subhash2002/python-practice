'''
s='subhash'
res=''
for ch in range(-1,-len(s)-1,-1):
    res+=s[ch]
print(res)

name='sathya'
result=''
for ch in name:
    result=ch+result
print(result)
    
num1='asd1'
l=[1,3,4]

print(list(zip(num1,l)))
'''

s='we are the poolu in bangalore'
l=[]
words=''
for char in s:
    if char==' ':
        l=l+[words]
        words=''
    else:
        words=words+char
l=l+[words]

revl=[]
ind=0
while ind!=len(l):
    res=l[ind]
    revl=[res]+revl
    res=''
    ind+=1

res=''
ind=0
for ele in revl: 
    if ind!=len(revl):
        res=res+ele+' '
    else:
        res=res+ele
    ind+=1
print(res)


'''
l=s.split()
l.reverse()

print(' '.join(l))
'''
str1='we are the poolu in bangalore'
empStr=''
temStr=''
for char in str1:
    if char ==' ':
        empStr=empStr+temStr+' '
        temStr=''
    else:
        temStr=char+temStr
empStr=empStr+temStr
print(empStr)
        
        
'''  
num=4
for row in range(num):
    for col in range(num):
        if row==0 or row==num-1 or col==0 or col==num-1:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
    
num=7
for row in range (num):
    for col in range (row+1):
        if row==num-1 or row==col or col==0:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
        
num=7
for row in range (num,0,-1):
    for col in range (row):
        if  row==num or col==0 or row==col+1:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

'''  
    
    
