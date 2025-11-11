'''
def outer(args):
    def inner(num1,num2):
        if num1==0 and num2==0:
            print('division is not possible')
            return
        elif num2==0:
            num1,num2=num2,num1
            args(num1,num2)
        else:
            args(num1,num2)
        
    return inner
@outer
def div(num1,num2):
    print(num1/num2)
    
div(0,0)
'''

def outer(func):
    def inner(*args):
        check=False
        for val in args:
            if val!=0:
                check=True
        if check==False:
            print('division not possible')
            return
        args=list(args)
        for i in range (len(args)):
            if args[i]==0 and i+1<len(args):
                args[i], args[i + 1] = args[i + 1], args[i]
                break
            
        func(*args)
            
            
        
    return inner


@outer
def div(*args):
    res=args[0]
    for val in args[1:]:
        res=res/val
    print(res)
    
div(0,0)
div(1,4,5)
