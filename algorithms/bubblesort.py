l=[21,23,56,6,4,2,1]
def bubble(l):
    for ind in range(len(l)-1,0,-1):
        for ind2 in range(ind):
            if l[ind2]<l[ind2+1]:
                l[ind2],l[ind2+1]=l[ind2+1],l[ind2]
    return (l)
print(bubble(l))
