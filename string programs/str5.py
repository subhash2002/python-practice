str1='subhash'
res=''
diff=ord('a')-ord('A')

for char in str1:
    if 'a'<=char<='z':
        res+=chr(ord(char)-diff)
    else:
        res+=char
print(res)

#to find all substrings

def substrings():
    a='boomerpunda'
    for i in range(len(a)):
        print(a[i:])
    print(100*'*')   
    for sv in range(len(a)):
        for ev in range(sv+1,len(a)+1):
            print(a[sv:ev])
        



#withoutslicing
def substrings2():
    a='madam'
    for i in range(len(a)):
       
        for ev in range(i+1,len(a)+1):
            res=''
            for ind in range(i,ev):
                res+=a[ind]
            print(res)

#sub palindromes
def subpalindromes1():
    a='madam'
    for sv in range(len(a)):
        for ev in range(sv+1,len(a)+1):
            res=''
            rev=''
            for ind in range(sv,ev):
                res+=a[ind]
                rev=a[ind]+rev
            if res==rev:
                print(res)

#largestsubstring
def larpalindrome():
    a='acvbbabbkml'
    l=''
    for sv in range(len(a)):
        
        for ev in range(sv+1,len(a)+1):

            res=''
            rev=''

            for ind in range(sv,ev):
                res+=a[ind]
                rev=a[ind]+rev

            if res==rev:
                if (len(res)>len(l)):
                    l=res
    print(l)


#count of characters
def count():
    a='engineering'
    res=''
    for char in a:
        if char not in res:
            res+=char
    for val in res:
        print(f'{val}-{a.count(val)}')

count()

    
















    
            

            
































