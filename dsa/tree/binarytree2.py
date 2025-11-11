class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

class tree:
    def __init__(self):
        self.root=None
    
    def add(self,data):
        if self.root==None:
            self.root=Node(data)
            return
        self.recurrsiveadd(data,self.root)
    
    def recurrsiveadd(self,data,node):
        if node.left==None:
            node.left=Node(data)
        elif node.right==None:
            node.right=Node(data)
        else:
            self.recurrsiveadd(data,node.left)
            
    def display(self,depth=0,node=None):
        if node is None:
            node=self.root
            if node is None:
                print('tree is empty')
                return
        print(' '* depth,node.data)
        
        if node.left is not None:
            self.display(depth+1,node.left)
        if node.right is not None:
            self.display(depth+1,node.right)
    
    def search(self,data):
        if self.root is not None:
            if self.root.data==data:
                print('data found')
                return 
            self.recurrsivesearch(data,self.root)
        else:
            print('tree is empty')
            
    def recurrsivesearch(self,data,node):
        if node.left and node.left.data==data:
            print('node found')
            return
        if node.right and node.right.data==data:
            print('node found')
            return
        if node.left:
            self.recurrsivesearch(data,node.left)
        if node.right:
            self.recurrsivesearch(data,node.right)
            
        
    
    def remove(self,data):
        if self.root is None:
            print('tree is empty')
            return
        if self.root.data==data:
            self.root=None
            return
        self.recurrsiveremove(data,self.root)
       
    def recurrsiveremove(self,data,node):
        if node.left and data==node.left.data :
            node.left==None
            return
        if node.right and node.right.data==data:
            node.right=None
            return
        
        if node.left:
            self.recurrsiveremove(data,node.left)
            
        if node.right:
            self.recurrsiveremove(data,node.right)
        
        
            

obj=tree()
obj.add(1)
obj.add(2)
obj.add(3)
obj.add(5)
obj.add(6)
obj.add(7)
obj.add(8)
obj.add(9)

obj.search(8)
            
            
        