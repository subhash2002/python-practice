def prime(num):
    if num >0:
        for val in range(2,num):
            if num%val==0:
                return False
            return True

def palindrome(num,dup,rev=0):
    while dup>0:
        rem=dup%10
        rev=rev*10+rem
        dup//=10
    return rev==num

     
def polyprime():
    if prime(num) and palindrome(num,num):
        return 'Poly prime'
    return 'not a palyprime'


num=11
a=polyprime()
print(a)
