def rev(num,res=0):
    pos=len(str(num))
    while num>0:
        rem=num%10
        res+=rem**pos
        num//=10
        pos=pos-1
    print(res)
    return res
def disarum(num):
    if rev(num)==num:
        return 'disarum'
    return 'not a disarum '
num=135
print(disarum(num))

        
        
    