class treenode():
    def __init__(self,data):
        self.data=data
        self.children=[]

class tree():
    def __init__(self):
        self.root=None
      
    def add(self,data,parentnode=None):
        node=treenode(data)
        if not self.root:
            self.root=node
            return
        
        findparent=self.findnode(parentnode,self.root)
        if not findparent:
            print('parent not found')
            return
        findparent.children.append(node)
        
    
    
    
    def findnode(self,data,node):
        if node.data==data:
            return node
        
        for child in node.children:
            nodefound=self.findnode(data,child)
            if nodefound:
                return nodefound
        return None
    def print(self,depth=0,node=None) :
        if not self.root :
            print('tree is empty')
            return
        if not node:
            node=self.root
        print(' '*depth,node.data)
        for child in node.children:
            self.print(depth+1,child)
      
    def remove(self, data):
        if not self.root:
            print('Tree is empty')
            return
        if self.root.data == data:
            self.root = None
            return
        parent_node = self.find_parent_node(data)
        if parent_node:
            for child in parent_node.children:
                if child.data == data:
                    parent_node.children.remove(child)
                    return
        print('Node not found')
        
    

    def find_parent_node(self, data, node=None):
        if node is None:
            node = self.root
        print(f'Checking node: {node.data}') 
        
        for child in node.children:
            if child.data == data:
                print(f'Found parent: {node.data} for child: {child.data}')
                return node
            node_found = self.find_parent_node(data, child)
            if node_found:
                return node_found
        print(f'Backtracking from node: {node.data} - "hii"')
        return None

            
           
    
tree1=tree()
tree1.add(1)
tree1.add(2,1)
tree1.add(3,1)
tree1.add('a',1)
tree1.add(4,2)
tree1.add(5,2)
tree1.add(6,3)
tree1.add(7,3)
tree1.print()
print('*'*20)
tree1.remove(1)
print('*'*20)
tree1.remove(10)
tree1.print()
