num=16
val=0
while val*val<=num:
    if val*val == num:
        print('ps')
    val+=1
else:
    print('not a perfect square')
'''
When val reaches 4, val * val equals 16, so "ps" is printed.
However, there is no break statement to stop the loop once a perfect square is found. Thus, val continues to increment.
Eventually, val becomes large enough that val * val exceeds num, and the while loop condition (val * val <= num) fails.
Since the loop ends without a break, the else block is executed, which prints "not a perfect square".

'''
#infinite loop
'''
num=16
val=0
while val*val<=num:
    if val*val == num:
        print('ps')
    else:
        val+=1
else:
    print('not a perfect square') #in this the if comes true the else will not get executed and no break  so there be infinite loop.
'''
    
#correct code for perfect square
num=16
val=0

while val*val<=num:
    if val*val==num:
        print('perfect square')
        break
    val+=1
else:
    print('not a perfect square')



num=123
res=0
res1=1

while num>0:
    rem=num%10
    res=rem+res
    res1=res1*rem
    num//=10
print(res,res1)
if res==res1:
    print('spy number')
else:
    print('not a spy number')




