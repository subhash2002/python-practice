l=[7,5,8,2,6,1,4,3,9,40]
def sep(l):
    if len(l)>1:
        mid=len(l)//2
        left=l[:mid]
        right=l[mid:]
        print(l,left,right)
        sep(left),sep(right)
        merge(l,left,right)
        print(l)
def merge(l,left,right):
    #print('args ', l,left,right)
    lin,rin,mind=0,0,0
    while lin<len(left) and rin<len(right):
        if left[lin]< right[rin]:
            l[mind]=left[lin]
            lin+=1
        else:
            l[mind]=right[rin]
            rin+=1
        mind+=1
    #print('listdum= ',l)
    while lin<len(left):
       l[mind]=left[lin]
       lin+=1
       mind+=1
    while rin<len(right):
        l[mind]=right[rin]
        rin+=1
        mind+=1
        
    #print('list= ',l)
sep(l)        
print(l)





from typing import List

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # Merge the two arrays
        mergedarray = nums1 + nums2
        mergedarray.sort()  # Sort the merged array
        
        n = len(mergedarray)
        
        # Check if the length is odd
        if n % 2 == 1:
            return float(mergedarray[n // 2])  # Middle element
        else:
            # If even, return the average of the two middle elements
            mid1 = mergedarray[n // 2 - 1]
            mid2 = mergedarray[n // 2]
             
            return (mid1 + mid2) / 2

# Example usage
solution = Solution()
result = solution.findMedianSortedArrays([1, 2,3], [67,56,80])
#print(result)



def longestPalindrome(s: str) -> str:
        longpalindrome=''
        for start in range(len(s)):
            string=''
            for end in range(start + 1, len(s) + 1):
                string=s[start:end]   
                if string==string[::-1]:
                    if len(string)>len(longpalindrome):
                        longpalindrome=string




def triplet():
    nums=[0,0,1,-1,0,-1,1]
    triplets = []

    for val1 in range(len(nums)):
        for val2 in range(val1+1,len(nums)):
            dum=[]
            for val3 in range(val2+1,len(nums)):
                if nums[val1]+nums[val2]+nums[val3]==0:
                    print(f'{nums[val1]}+{nums[val2]}+{nums[val3]}=0')
                    dum=[nums[val1]]+[nums[val2]]+[nums[val3]]
                    #dum.sort()
                    if dum not in triplets:
                         triplets+=[dum]
    print(triplets)

  
                  








