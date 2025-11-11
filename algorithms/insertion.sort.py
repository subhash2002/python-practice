
def insertionsort(l):
    for i in range(1,len(l)):
        h=i
        value=l[i]
        while h>0 and value<l[h-1]:    
            l[h]=l[h-1]
            h-=1
        l[h]=value
    print(l)
l=[21,34,5,33,8,15]
insertionsort(l)
            
            
        
        
    
