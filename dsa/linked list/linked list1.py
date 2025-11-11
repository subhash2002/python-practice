'''
class note:
    a=0
a=note()
a.b=5
note.animal='cat'
print(a.a,a.b)
print(note.animal,a.animal)

'''

class node:                                                                          
    def __init__(self,data):
        self.data=data
        self.pointer=None
class Linkedlist:
    def __init__(self):
        self.head=None
        
    def add(self,data):
        newnode=node(data)
        
        if self.head==None:
            self.head=newnode
            
            
        else:
            cur=self.head
            while(cur.pointer is not None):
                cur=cur.pointer
            cur.pointer=newnode
            
    def print(self):
        cur=self.head
        while(cur is not None):
            print(cur.data ,'->',end=' ')
            cur=cur.pointer
        print('')
            
    def remove(self,data):
        if self.head!=None:
            h=self.head
            if data==h.data:
                self.head=h.pointer
                return
            while(h.pointer!=None):
                if h.pointer.data==data:
                    h.pointer=h.pointer.pointer
                    print(h.pointer.data)
                    return
                h=h.pointer
            print(f"Element {data} not found in the list.")
        else:
            print("List is empty, nothing to remove.")
            
     #reverse linked list       
    def reverse(self):
        cur=self.head
        prev=None
        while(cur!=None):
            temp=cur.pointer
            cur.pointer=prev
            prev=cur
            cur=temp
        self.head=prev
        
    #remove element from the back 
    def remove_back(self,n):
        dummy=node(0)
        dummy.pointer=self.head
        fast=dummy
        slow=dummy
        for i in range(n):
            if fast.pointer is not None:
                fast = fast.pointer
            else:
                print(f"List has fewer than {n} elements.")
                return
        while fast.pointer is not None:
            fast=fast.pointer
            slow=slow.pointer
        if slow.pointer is not None:
            slow.pointer = slow.pointer.pointer
        
        self.head = dummy.pointer
        
                          
                        
            
       
obj1=Linkedlist()
obj1.add(12)
obj1.add(32)  
obj1.add(34)
obj1.add(67)
'''
obj1.remove(32)
obj1.remove(56)

obj1.reverse()
obj1.print()

obj1.reverse()
obj1.print()
'''
obj1.remove_back(2)

obj1.print()

