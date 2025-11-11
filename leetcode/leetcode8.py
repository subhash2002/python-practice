class Solution:
    def myAtoi(self, s: str) -> int:
        condition=True
        res=''
        s=s.lstrip()
       
        if not s:
            return 0
        if s[0]=='-':
            condition=False  
            s=s[1:]
        elif s[0]=='+':
            s=s[1:]  
        elif not ('0'<= s[0] <='9'): 
            return 0
        for char in range (0,len(s)):
            if '0'<=s[char] <='9':
                res+=s[char]
            else:
                break
        return -int(res) if not condition else int(res)

sol=Solution()
res=sol.myAtoi('-42')
print(res)



class Solution2:
    def myAtoi(self, s: str) -> int:
        s = s.lstrip()  # Step 1: Remove leading whitespace
        if not s:
            return 0  # If string is empty after removing spaces, return 0

        sign = 1  # Step 2: Handle sign
        i = 0
        if s[i] == '-':
            sign = -1
            i += 1
        elif s[i] == '+':
            i += 1

        if i >= len(s) or not ('0' <= s[i] <= '9'):  # First character must be a digit
            return 0

        res = 0
        while i < len(s) and '0' <= s[i] <= '9':  # Step 3: Read digits
            res = res * 10 + int(s[i])
            i += 1

            # Step 4: Check for 32-bit integer overflow
            if sign * res < -2**31:
                return -2**31
            if sign * res > 2**31 - 1:
                return 2**31 - 1

        return sign * res  # Step 5: Return final integer
