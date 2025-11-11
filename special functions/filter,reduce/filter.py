def primef(num):
    if (num>1):
        for val in range(2,num//2+1):
            if num%val==0:
                return 0
        return 1
    return 0
for num in filter(primef,range(0,25)):
        print(f'{num}  is prime')
        
        
def primem(num):
    if (num>1):
        for val in range(2,num//2+1):
            if num%val==0:
                return (f'{num}  is  not prime')
        return (f'{num}  is prime')
    return (f'{num}  is not prime')
    
for val in map (primem,range(1,7)):
    print(val)
    

