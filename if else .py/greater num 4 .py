a=10
print(a)

num1=int(input())
num2=int(input())
num3=int(input())
num4=int(input())

if num1>num2:
    if num1>num3:
        if num1>num4:
            print("f {num1} is 1greater")
        else:
            print("f {num4} is 2greater")
    else:
        if num3>num4:
            print("f {num3} is 3greater")
        else:
            print("f {num4} is 4greater")
else:
    if num2>num3 :
        if num2>num4:
            print("f {num2} is 5greater")
        else:
            print("f {num4} is 6greater")
    else :
        if num3>num4:
            print("f {num3} is 7grater ")
        else :
            print(num4, "is 8greater")
            


            
