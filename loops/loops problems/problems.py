#emrip number
'''
num=13
dup=num
res=0
pos=10**(len(str(num))-1)
print(pos)
if num>1:
    while num>0:
        rem=num%2
        res=res+rem*pos
        pos=pos//10
        num=num//10
    if dup!=res:
        for val1 in range(2,dup//2+1):
            if dup%val1==0:
                print('not a emrip number')
                break
        else:
            for val2 in range(2,res//2+1):
                if res%val2==0:
                    print('not a emprip number')
                    break
            else:
                print('emrip number')
    else:
        print('not a emrip number')
else:
    print('not a emrip number
'''

#palyprime
'''

num=11
dup=num
res=0
pos=10**(len(str(num))-1)
while num>0:
    rem=num%10
    res=res+rem*pos
    num//=10
    pos//=10
print(res)
if res==dup:
    if dup>1:
        for i in range (2,dup//2+1):
            if dup%2==0:
                print('not a polyprime')
                break
        else:
            print('palyprime')
    else:
        print(' not palyprime')
else:
    print('Not a Palyprime')
               
'''

num=11
if num>0:
    for val in range (2,num//2+1):
        if num%val==0:
            print('not a palyprime')
            break
    else:
        dup=num
        res=0
        pos=10**(len(str(num))-1)
        while num>0:
            rem=num%10
            res=res +rem*pos
            num//=10
            pos//=10
        if dup==res:
            print('palyprime')
        else:
            print('NOT A PALYPRIME')
        print(res)

else:
    print('NOT A palyprime')

                




































