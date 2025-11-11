l=[2,7,15,16]
def tp(l,target):
    left=0
    right=len(l)-1
    while left<right:
        if l[left]+l[right]==target:
            return l[left],l[right]
        
        elif l[left]+l[right]>target:
            right-=1
            
        elif l[left]+l[right]<target:
            left+=1

res=tp(l,9)


def triplet(nums):
    res=[]
    nums.sort()
    if len(nums)<3:
        return []
    for cons in range(0,len(nums)-2):
        a=nums[cons]
        l=cons+1
        r=len(nums)-1
        while l<r:
            s=a+nums[l]+nums[r]
            if s==0 :
                if [a,nums[l],nums[r]] not in res:
                      res+=[[a,nums[l],nums[r]]]
                l+=1
                r-=1
            elif s>0:
                r-=1
            elif s<0:
                l+=1
    return res





class Solution:
    def threeSum(self, nums):
        triplets = []
        for val1 in range(len(nums)):
            for val2 in range(val1+1,len(nums)):
                dum=[]
                for val3 in range(val2+1,len(nums)):
                    if nums[val1]+nums[val2]+nums[val3]==0:                     
                        dum=[nums[val1]]+[nums[val2]]+[nums[val3]]
                        dum.sort()
                        if dum not in triplets:
                            triplets+=[dum]
        return triplets
solution=Solution ()
result=solution.threeSum([-1,0,1,2,-1,-4])



def maxwater(h):
    maxiwater=0
    for ind1 in range(len(h)):
        for ind2 in range(ind1+1,len(h)):
            count=ind2-ind1
            if h[ind1] < h[ind2]:
                minival = h[ind1]
            else:
                minival = h[ind2]
            if maxiwater<count*minival:
                maxiwater=count*minival                
    return (maxiwater)
maxwater([1,8,6,2,5,4,8,3,7])



#two pointer
def maxarea(h):
    l=0
    r=len(h)-1
    res=0
    while l<r:
        d=r-l
        mini=h[l] if h[l]< h[r] else h[r]
        currentarea=d*mini
        if currentarea>res:
            res=currentarea
        if h[l]>h[r]:
            r-=1
        else:
            l+=1
    print(res)
maxarea([1,8,6,2,5,4,8,3,7])           

strs=['a','ab','abc']

print(max(strs,key=len))

var='subhash'
var=var[:len(var)-1]
print(var)

    









    
    
