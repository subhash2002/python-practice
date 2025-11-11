#to reverse a list

def method1():
    list1=[1,2,3,4,5]
    rev=[]
    for ele in range(len(list1)-1,-1,-1):
        rev+=[list1[ele]]
    print(rev)

def method2():
    list1=[1,2,3,4,5]
    
    for ind in range(len(list1)//2):
        list1[ind],list1[-ind-1]=list1[-ind-1],list1[ind]
    print(list1)


def addition(target):
    list1=[1,2,3,4,5]
    for ind1 in range(len(list1)-1):
        for ind2 in range(ind1+1,len(list1)):
            if list1[ind1]+list1[ind2]==target:
                print(list1[ind1],list1[ind2])
        
addition(6)  
        
      
