s='hello hi bruh the mosamana pettai'
def reverse(s):
    string1=''
    l=[]
    res=''
    for char in s:
        if char ==' ':
            l+=[res]
            res=''
        else:
            res=res+char
    l+=[res]
    for ind in range(len(l)-1,-1,-1):
        if ind==0:
            string1=string1+l[ind]
        else:
            string1=string1+l[ind]+' '
    print(string1)
        
    print(len(s)==len(string1))  

def reverse2(s):
    string2=''
    res=''
    for char in s:
        if char==' ':
            if string2=='':
                string2=res+string2
                res=''
            else:
                string2=res+' '+string2
                res=''
        else:
            res+=char
    string2=res+' '+string2
    print(string2)
    print(len(s)==len(string2))
    print(string2.count(' '))
                
reverse2(s)             
