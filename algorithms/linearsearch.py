def linear_recurrsion(target,l,ind=0):
    if ind>len(l)-1:
        return -1
    if l[ind]==target:
        return ind
    return linear_recurrsion(target,l,ind+1)
        

#print(linear_recurrsion(2,[3,4,5,2,1,4,9]))

def binary (l,target):
    low =0
    high=len(l)-1

    while(low<=high):
        mid=(low+high)//2
        if l[mid]==target:
            return mid
        elif l[mid]>target:
            high=mid-1
        elif l[mid]<target:
            low=mid+1
    else:
        return -1
#print(binary([1,2,6,7,8,9,10],6))

def bubble(l):
    for i in range(len(l)-1,0,-1):
        for j in range(i):
            if l[j]>l[j+1]:
                l[j],l[j+1]=l[j+1],l[j]
    print(l)
#bubble([2,1,4,0,9,5])

def quicksort(l):
    if len(l)<=1:
        return l
    pivot=l[0]
    left=[ele for ele in l[1:] if ele<=pivot]
    right=[ele for ele in l[1:] if ele>pivot]
    print(left,pivot,right)
    return quicksort(left)+[pivot]+quicksort(right)
# print(quicksort([4,6,1,2,10,3,7]))



def selectionsort(l):
    for ind1 in range(len(l)-1):
        li=ind1
       
        for ind2 in range(ind1+1,len(l)):
            if l[ind2]<l[li]:
                
                li=ind2
                
        l[ind1],l[li]=l[li],l[ind1]
        print(l)
    print(l)

#selectionsort([9,3,10,8,32,1,5,-1,7])






















