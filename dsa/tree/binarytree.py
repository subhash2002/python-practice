class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
        
        
class binarytree():
    def __init__(self):
        self.root=None

    def add(self,data):
        if not self.root:
            self.root=Node(data)
            return
        self.recursiveadd(data,self.root)

    def recursiveadd(self,data,node):
        if  not node.left:
            node.left=Node(data)
        elif  not node.right:
            node.right=Node(data)
        else:
            self.recursiveadd(data,node.left)
    def display(self,depth=0,node= None):
        if not node:
            node=self.root
        print(' '*depth,node.data)
        if node.left is not None:
            self.display(depth+1,node.left)
        if node.right is not None:
            self.display(depth+1,node.right)
bintree=binarytree()
bintree.add(1)
bintree.add(2)
bintree.add(3)
bintree.add(4)
bintree.add(5)
bintree.add(6)
bintree.add(7)
bintree.display()
