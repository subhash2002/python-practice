
def found(s):
    for i in s:
        if s.count(i)==1:
            return i
    return -1

string='subhash love muslim doli'

result=found(string)

if result!=-1:
    print (result)
else:
    print ('no character')


'''

s='acddvda'
res=''
for char in s :
    if char in 'aeiou' and char not in res:
         res+=char
print(res)
'''
s='aaabb'
#2a3b
set1=set(s)
res=''
for char in set1:
    count=s.count(char)
    res=res+str(count)+char
print(res)

#another method   
uniStr=''
for char in s:
    if char not in uniStr:
        uniStr+=char
resStr=''
for char1 in uniStr:
    count=0
    for char2 in s:
        if char1==char2:
            count+=1
    resStr=resStr+str(count)+char1
print(resStr)


s='madam'
for st in range(len(s)):
    for ev in range(st+1,len(s)+1):
        substr=''
        for val in range(st,ev):
            substr+=s[val]
        print(substr)
        
    
    








    
    
