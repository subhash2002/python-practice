'''
try:
    def fun():
        a=10
    print(a)
 

except Exception as err:
    print(f'error occuerd {err}')
else:
    print('no error ')   

finally:
    print('finaaly executing')
''' 

try:
    try:
        def fun():
            a=10
        print(a)
    finally:
        print('inner finally')
    
        
except Exception as err:
        print(f'error occuerd {err}')

try:
    def prime(num):
        if num>1:
            for val in range(2,int((num**0.5)+1)):
                if num%val==0:
                    raise Exception
        else:
            raise Exception
    prime(12)
except  Exception as msg:
    print(msg)
else:
    print('prime')
             

    