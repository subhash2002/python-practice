l=['10','6','9','3','+','-11','*','/','*','17','+','5','+']
stack=[]
for i in l:
    list1=['+','*','-','/']
    if i not in list1:
        stack+=[int(i)]
    else:
        a=stack.pop()
        b=stack.pop()
        if i=='+':
            stack+=[a+b]
        elif i=='-':
            stack+=[b-a]
        elif i=='/':
            stack+=[int(b/a)]
        elif i=='*':
            stack+=[b*a] 
print(stack)
#leetcode 150


#leetcode 682 
def base(l):
    stack=[]
    list1=['+','C','D']
    for char in l:
        var=0
        if char not in list1:
            stack+=[int(char)]
        else:
            a=stack[-1]
            if char=='+':
                b=stack[-2]
                stack+=[a+b]
            elif char=="D":
                stack+=[a*2]
            elif char=='C':
                stack.pop()
    print(stack)
    val=0
    for ele in stack:
        val+=ele
    stack=[val]
    return(stack[-1])
        

print(base(["5","2","C","D","+"]))

           
                
                
                
            
        
        
    
    
