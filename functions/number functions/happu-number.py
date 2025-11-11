def check(num,res=0):
    while num>0:
        rem=num//10
        res=res+rem**2
        num//=10
    return res
def happy(num):
    while  num>9:
        num=check(num)
    print(num)
        
    if num==1 or num==7:
        return 'happy number'
    return 'not a happy number'

num=19
print(happy(num))

    