class Graph:
    def __init__(self):
        self.graph={}
    
    def addvertex(self,vertex):
        if vertex not in self.graph:
            self.graph[vertex]=[]
        else:
            print('vertex available')
    
    def addedges(self,vertex1,vertex2,is_directed=False):
        self.addvertex(vertex1)
        self.addvertex(vertex2)
        self.graph[vertex1].append(vertex2)
        if not is_directed:
            self.graph[vertex2].append(vertex1)
            
    def Display(self):
        for key,value in self.graph.items():
            print(key,'=>',value)
            
    def getVertices(self):
        for i in self.graph:
            print(i)
            
    def getEdges(self):
        for key ,value in self.graph.items():
            for vertex in value:
                print((key,vertex))
                
    def removevertex(self,vertex):
        if vertex in self.graph:
            del self.graph[vertex]
            
            for i in self.graph:
                if vertex in self.graph[i]:
                    self.graph[i].remove(vertex) 
                    
    def isEdge(self,vertex1,vertex2):
        return  vertex1 in self.graph[vertex2] or vertex2 in self.graph[vertex1]
    
    def removeEdge(self,vertex1,vertex2):
        if vertex1 in self.graph[vertex2] :
            self.graph[vertex2].remove(vertex1)
        if vertex2 in self.graph[vertex1] :
            self.graph[vertex1].remove(vertex2)
            
    def DFS(self,start,visitedvertex=set()):
        if start not in visitedvertex:
            visitedvertex.add(start)
            print(start,end=' ')
            
        for child in  self.graph[start]:
            if child not in visitedvertex:
                self.DFS(child,visitedvertex)
    
    def BFS(self,start):
        visitedVertices={start}
        queue=[start]
        
        while len(queue) >0:
            current=queue.pop(0)
            print(current,end=' ')
            
            for child in self.graph[current]:
                if child not in visitedVertices:
                    visitedVertices.add(child)
                    queue.append(child)

def shortestpath(self,start,end):
    visitedVertices={start}
    queue=[(start,[start])]
        
    while len(queue) >0:
        current,path=queue.pop(0)
        
            
        for child in self.graph[current]:
            if child==end:
                return path+[child]
                
            if child not in visitedVertices:
                visitedVertices.add(child)
                queue.append((child,path+[child]))    
    return None
Graph1=Graph()

Graph1.addedges('A','B')
Graph1.addedges('A','C')
Graph1.addedges('A','D')
Graph1.addedges('C','B')
Graph1.addedges('C','F')
Graph1.addedges('D','E')
Graph1.addedges('G','H')
Graph1.Display()
# print('*'*20)
# Graph1.getEdges()
# print('*'*20)
# Graph1.removevertex('C')
# Graph1.Display()
# print('*'*20)
# Graph1.removeEdge('A','B')
# Graph1.Display( )


Graph1.DFS('A')
print()
Graph1.BFS('A')


            
        