fun=lambda val1,val2:val1+val2

print(fun(1,2))

for i in range(4):
    print(fun(i,i))
    
    
print('\n'.join(list(map(lambda val:val*'*',range(1,5)))))

print('\n'.join(list(map(lambda space,stars:' '* space + '*'*stars,range(4,-1,-1),range(1,5)))))