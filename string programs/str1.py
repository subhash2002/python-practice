'''
s='subhash'
for sv in range(0,len(s)):
    for ev in range(sv+1,len(s)+1):
        res=''
        for ch in range(sv,ev):
            res+=s[ch]
        print(res)



s='madam'
for sv in range(0,len(s)):
    for ev in range(sv+1,len(s)+1):
        res=''
        for ch in range(sv,ev):
            res+=s[ch]
        rev=''
        for val in range(len(res)-1,-1,-1):
            rev+=res[val]
        if res==rev:
            print(res)
            



s='madam'
l=[]
for sv in range(0,len(s)):
    for ev in range(sv+1,len(s)+1):
        res=''
        for ch in range(sv,ev):
            res+=s[ch]
        rev=''
        for val in range(len(res)-1,-1,-1):
            rev+=res[val]
        if res==rev:
            l.append(res)

print(max(l,key=len))

'''
'''
s='subhash'
l=[]
for sv in range(0,len(s)):
    for ev in range(sv+1,len(s)+1):
        res=''
        for ch in range(sv,ev):
            res+=s[ch]
        l.append(res)

print(max(l,key=len))






word='AsdfGHl'
res=''
for ch in word:
    if 'A'<=ch<='Z':
        res+=chr(ord(ch)+32)
    else:
        res+=chr(ord(ch)-32)
print(res)

'''

'''

word='subhash'

def fun():
    for ch in word:
        if word.count(ch)==1:
            return ch

print(fun())



l=[12,3,2]
l.sort()
print(l)



from typing import List
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        mergedarray=nums1+nums2
        mergedarray.sort()
        median=0
        count=0
        if len(mergedarray)>=2:
            for ele in mergedarray:
                median+=ele
                count+=1
            return (median/count)
        
        for ind in range(1,len(mergedarray)-1):
            median+=mergedarray[ind]
            count+=1
        return (median/count)
solution=Solution()
print(solution.findMedianSortedArrays([1],[2]))
            

'''













