def addition(num,res=0):
    if num==0:
        return res
    res=num%100
   
    return  res+addition(num//100)


num=2025
if num==addition(num)**2:
    print('tech number')

else:
    print('not a tech number')
    
