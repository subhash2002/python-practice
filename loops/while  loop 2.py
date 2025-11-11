'''
i=1
while i<=5:
    print('hai',i)
 '''

i=1
while i<=5:
    print('hai',i)  
    i=i+1
    
'''The purpose of adding i += 1 is to control the number of times the loop runs. Without it, the loop would repeat indefinitely because i would always remain 1, meaning the condition i <= 5 would always be True.'''
'''
i=0
while i==i+1<=10:
    print(i)
    
The issue is that i = i + 1 is an assignment operation, and Python doesn’t allow assignments within a while condition
like this. To increment i and check the condition in the loop,
you can separate the assignment and comparison. Here’s the corrected version:
'''
'''
i=0
while i<10:
    i=i+1
    print(i) 



i=2
while i<=20:
    print(i)
    i+=2

 
i=20
while(i>=-2):
    print(i)
    i-=2
'''
'''
i = 1
while i <= 3:           # Outer loop
    j = 1
    while j <= 2:       # Inner loop
        print(i, j)
        j += 1
    i += 1

while i <= 4:
    j=5
    while j <= 8:       # Inner loop
        print(i, j)
        j += 1
        i+= 1 

 #Example 1: i increments only after each complete run of the inner loop, leading to a stable nested loop pattern.
#Example 2: i increments within the inner loop, making it increase much faster, causing both loops to exit sooner.
i = 1
while i <= 4:
    j=5
    while j <= 8:       # Inner loop
        print(i, j)
        j += 1
    i+= 1   
     
i = 1
j=5
while i <= 4:
    while j <= 8:
        print(i, j)
        j += 1
    i+=1                            # Example 1 resets j for each iteration of the outer loop, so it produces pairs for all values of i from 1 to 4 and j from 5 to 8.
                                  #Example 2 does not reset j inside the loop, which will likely cause unexpected results or errors because j is used without being properly reset.
         


'''
fact=1
i=4
while i>0:
    fact=fact*i
    i-=1
print(fact)    
   
