def check(s):
    d={'(':')','[':']','{':'}'}
    st=[]
    for i in s:
        if i in d.keys():
            st.append(i)
            print('append ',i,' list ',st)
        else:
            if st==[]:
                return False
            else:
                if d[st[-1]]==i:
                    st.pop()
                    print('pop ',i,' list ',st)
                else:
                    return False
    if st==[]:
        return True
    return False
    # d={'(':')','[':']','{':'}'}
    # stack=[]

    # for i in s:
    #     if i=='(' or i=='[' or i=='{':
    #         stack.append(i)
    #         print(i)
    #     else:
    #         if stack==[]:
    #             return False
    #         else:
    #             if i==')':
    #                 if stack[-1]=='(':
    #                     stack.pop()
    #                 else:
    #                     return False
                
                       
    #             elif i==']':
    #                 if stack[-1]=='[':
    #                     stack.pop()
    #                 else:
    #                     return False
                        
    #             elif i=='}':
    #                 if stack[-1]=='{':
    #                     stack.pop()
    #                 else:
    #                     return False
                    
                        
    # if stack==[]:
    #     return True
    # return False

print(check('(])'))
                
