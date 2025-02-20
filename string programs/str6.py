#aaa2a

def main():
    var='aaabbddd'
    res=''
    count=1
    for i in range(len(var)-1):
        if var[i]==var[i+1]:
            count+=1
        else:
            res+=str(count)+var[i]
            count=1
    res+=str(count)+var[i+1]
    print(res)

def main2():
    var='31a7b4c2d'
    res=''
    num=''
    for char in var:
        if '0'<=char<='9':
            num+=char
        else:
            res+=int(num)*char
            num=''
    print(res)

#first non repeating char in string
def find(s):
    for char in s:
        if s.count(char)==1:
            return char
var=find('shsh')

#non repeating char in string
def norepeat(s):
    nonrepeat=[]
    for char in s:
        if s.count(char)==1:
            if char not in nonrepeat:
                nonrepeat+=[char]
    print(nonrepeat)
norepeat('asdfghh')
            
            




            
        



    

