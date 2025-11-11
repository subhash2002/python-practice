num=5

for row in range(1,num+1):
    for val in range(num,num-row,-1):
        print(val,end=' ')
    print()


num=5
for row in range(num,0,-1):
    for val in range(row,0,-1):
        print(val,end=' ')
        

    print()
    
for row in range(num):
    for st in range(num-row):
        print('*',end=' ')
    print()

a='subhash'
print(a[::-1])


def bubble_sort(arr):
    n=len(arr)
    for i in range (n-1):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr

arr=[64,34,25,12,22,11,90]

    

def quick_sort(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[len(arr)//2]
    left=[x for x in arr if x<pivot]
    middle=[x for x in arr if x==pivot]
    right=[x for x in arr if x>pivot]
    return quick_sort(left)+middle+quick_sort(right)

arr = [10,12,11, 7, 8, 9, 1, 5]




def insertion_sort(arr):
    # Traverse from the second element to the last
    for i in range(1, len(arr)):
        key = arr[i]  # The element to be positioned
        j = i - 1

        # Move elements of arr[0...i-1] that are greater than the key
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        
        # Place the key in its correct position
        arr[j + 1] = key
    
    return arr


def matrix():
    row=3
    column=3
    matrix1=[]
    for i in range(row):
        l=[]
        for c in range (column):
            ele=int(input('enter the element: '))
            l.append(ele)
        matrix1.append(l)
    print(matrix1)
    print()
 
        

