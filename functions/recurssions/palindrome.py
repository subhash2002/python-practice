def reverse(num,result=0):
    if num==0:
        return result
    return reverse(num//10,result*10+num%10)
num=1498
print(reverse(num))

#integer  to binary

def binary(num,pos=1,result=0):
    if num==0:
        return result
    return binary(num//2,pos*10,(num%2)*pos+result)
num=13
print(binary(num))
    


#binary to integer
def integer(num,pos=0,res=0):
    if num==0:
        return res
    return integer(num//10,pos+1,(num%10)*2**pos+res)
num=1101
print(integer(num))


#lcm

def lcmnum(num1,num2,lcm=None):
    if lcm ==None:
        lcm=max(num1,num2)
    
    if lcm%num1==0 and lcm%num2==0:
        return lcm
    else:
        return lcmnum(num1,num2,lcm+lcm)

print(lcmnum(12,30))



def special(num,fact=1,res=0):
    if fact>=num//2+1:
        return 0
    res=factorial(num,fact)
    return res+special(num,fact+1)
def factorial(num,fact):
    if num%fact==0:
        return fact
    return 0
print(special(28))


def special(num,fact=1,res=0):
    if fact>=num//2+1:
        return 0
    if num%fact==0:
        res=fact
    else:
        res=0
    return res+special(num,fact+1)

print(special(28))



def prime(num,fact=2):
    if fact>num//2:
        return 'prime'
    if num%fact!=0:
        return prime(num,fact+1)
        
    return('not a prime')
    

print(prime(13))


def PRIME(num,fact=1,fcount=0):
    if fact>num:
        return 0
    if num%fact==0:
        fcount+=1
    return fcount+PRIME(num,fact+1)
    

print(PRIME(24))

















































    
