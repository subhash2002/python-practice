class BST:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None
        
class tree():
    def __init__(self):
        self.root=None
    
    def add(self,data):
        if self.root is None:
            self.root=BST(data)
            return 
        self.recurrsiveadd(data,self.root)
    
    def recurrsiveadd(self,data,node):
        if data<node.data:
            if node.left is None:
                node.left=BST(data)
            else:
                self.recurrsiveadd(data,node.left)
        elif data>node.data:
            if node.right is None:
                node.right=BST(data)
            else:
                self.recurrsiveadd(data,node.right)
                
    def display(self):
        #self.inorder(self.root)
        self.inorder(self.root)
    
    def inorder(self, node):
        if not node:
            return None
        if node:
            self.inorder(node.left)
            print(node.data, end=" ")
            self.inorder(node.right)
            
    def postorder(self,node):
        if not node :
            return 
        print(node.data,end=' ')
        self.postorder(node.left)
        self.postorder(node.right)
            
    def preorder(self,node):
        if node is None:
            return
        self.preorder(node.left)
        self.preorder(node.right)
        print(node.data,end=' ')
    
    def remove(self,data):
        if self.root==None:
            print('tree is empty')
            return
        if self.root.data==data:
            self.root=None
            return
        self.recurrsiveremove(data,self.root)
        
    def recurrsiveremove(self,data,node):
        if node.left and node.left.data==data:
            node.left=None
            return
        elif node.right and node.right.data==data:
            node.right=None
            return
        elif data < node.data:
            self.recurrsiveremove(data,node.left)
        elif data > node.data:
            self.recurrsiveremove(data,node.right)
            
    def search(self,data):
        node=self.recurrsivesearch(data,self.root)
        if node:
            print('true')
            return
        print('false')
        
    def recurrsivesearch(self,data,node):
        if not node:
            return None
        if node.data==data:
            return node
        elif data < node.data:
            return self.recurrsivesearch(data,node.left)
        elif data > node.data:
            return self.recurrsivesearch(data,node.right)
            
    
        
tree1=tree()
tree1.add(2)
tree1.add(3)
tree1.add(6)
tree1.add(47)
tree1.add(5)
tree1.add(9)
tree1.add(4)
tree1.add(71)
tree1.add(89)

tree1.display()
print()

tree1.remove(5)
tree1.display()
print()

tree1.search(45)

def balanced_insert(arr, tree2):
    if not arr:
        return
    mid = len(arr) // 2
    tree2.add(arr[mid])
    balanced_insert(arr[:mid], tree2)  # Insert left half
    balanced_insert(arr[mid+1:], tree2)  # Insert right half

tree2 = tree()
sorted_values = [1, 2, 3, 4, 5, 6, 7, 8]
balanced_insert(sorted_values, tree2)

tree2.display()  # Output: 1 2 3 4 5 6 7 8 (Balanced BST)

