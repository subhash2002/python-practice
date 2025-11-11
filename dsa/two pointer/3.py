#leetcode 121
def sell(prices):
    l=0
    r=1
    m=0
    while r<len(prices):
        if prices[r]> prices[l]:
            profit=prices[r]-prices[l]
            if profit>m:
                m=profit
        else:
            l=r
        r+=1
    return m

print(sell([7,6,4,1]))              
    
    
#75 sort colors

def sortcol(col):
    l=0
    r=len(col)-1
    i=0
    while i<=r:
       #print(i,l,r)
        if col[i]==0:
            col[i],col[l]=col[l],col[i]
            l+=1
            i+=1
        elif col[i]==2:
            col[i],col[r]=col[r],col[i]
            r-=1
        else:
            i+=1
        #print(col)
    return col
print(sortcol([2,1,2,0,0,1]))

            
