def fact (num,f=1):
    while num>0:
        f*=num
        num=num-1
    return f
def add(num,res=0):
    while num>0:
        rem=num%10
        res+=fact(rem)
        num//=10
    return res
def strong(num):
    if add(num)==num:
        return 'strong '
    return ('not strong')
num=144
print(strong(num))
        

        