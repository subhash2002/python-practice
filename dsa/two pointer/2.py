def palindrome(a):
    right=len(a)-1
    left=0
    for ind in range(len(a)//2):
        print(right,left)
        if a[right]!=a[left]:
            return False
        left+=1
        right-=1
    return True
print(palindrome('abcba'))
