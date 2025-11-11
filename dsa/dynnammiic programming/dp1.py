def feb(length):
     dp=[0]*length
     dp[0],dp[1]=1,1
     print(dp)
     for i in range(2,length):
         dp[i]=dp[i-1]+dp[i-2]
     print(dp)
feb(9)
    
     
def rob(nums):
        val1=0
        val2=0
        for i in range(0,len(nums),2):
            val1 +=nums[i]
        for i in range (1,len(nums),2):
            val2 +=nums[i]
        print(max(val1,val2))
rob([2,7,9,3,1])

     
     