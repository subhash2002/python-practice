cards=[12,11,10,8,7,5,3,2,1]
target=7

test={'input':{'cards':[12,11,10,8,7,5,3,2,1],'target':5},'output':5}


print(test['input']['target']==test['output'])

tests=[]
tests.append(test)
print(tests)

def locate_card(cards,target):
    ind=0
    while len(cards)>ind:
        if cards[ind]==target:
            return ind
        ind+=1
    return -1

print(locate_card(cards,target))
print(locate_card(test['input']['cards'],test['input']['target']))

'''
import jovian
from jovian.pythondsa import evaluate_test_case
evaluate_test_case(locate_card,test)

'''

def find(s):
    strings=[]
    for i in range(0,len(s)):
        for ind in range(i+1,len(s)+1):
            string=''
            for ind2 in range(i,ind):
            
                string+=s[ind2]
            
            strings.append(string)
    unistrings=[]
    for ele in strings:
        set1=set(ele)
        if len(ele)==len(set1):
            unistrings+=[ele]
    print(unistrings)

    lenght=0
    for ele in unistrings:
        if lenght<len(ele):
            lenght=len(ele)
    return lenght
        
        
        
    
    
print(find("pwwkew"))




class Solution:
    def lengthOfLongestSubstring(self,s):
        max_length = 0
        substring = ""
    
        for char in s:
   
            if char in substring:
                    substring = substring[substring.index(char) + 1:]  
            substring += char
            max_length = max(max_length, len(substring))
        
        print(max_length)
        return max_length
    

solution=Solution()
solution.lengthOfLongestSubstring('aavhnrnst')

        


        
