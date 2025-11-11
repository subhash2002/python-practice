def factorial(num,fact=1):
    if num==0:
        return 1
    return num*factorial(num-1)

l=[1,2,3,4]   
for num in map(factorial,l):
    print(num)
print(list(map(factorial,l)))




num=4
for val in range(1,num+1):
    print((lambda val:'* '*val)(val))
