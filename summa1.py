def lcm(num1,num2):
    if num1>num2:
        lcm=num1
    else:
        lcm=num2
    while True:
        if lcm%num1==0 and lcm%num2==0:
            return lcm
        lcm+=lcm
print(lcm(4,6))

def gcd(num1,num2):
    if num1>num2:
        gcd=num2
    else:
        gcd=num1
    while True:
        if  num1%gcd ==0 and num2 %gcd ==0 :
            return gcd
        gcd-=1
print(gcd(30,55))