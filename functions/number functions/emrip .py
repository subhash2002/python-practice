def prime(num):
    if num>0:
        for val in range(2,num//2+1):
            if num%val==0:
                return False
        return True
    return False
def reverse(num,rev=0):
    pos=10**(len(str(num))-1)
    while num>0:
        rem=num%10
        rev=rev+rem*pos
        num//=10
        pos//=10
    
    return rev
def emprip(num):
    var=reverse(num)
  
    if prime(num) and prime(var) and num!=var:
       
        return 'emprip number'
    return 'not a emrip number'
num=15
print(emprip(num))
        

