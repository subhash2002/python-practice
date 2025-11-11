class graph:
    def __init__(self):
        self.graph={}
        
    def add_vertex(self,vertex):
        if vertex not in self.graph:
            self.graph[vertex]={}
            
    def add_edges(self,from_vertex,to_vertex,weight,isDirected=False):
        self.add_vertex(from_vertex)
        self.add_vertex(to_vertex)
        self.graph[from_vertex][to_vertex]=weight
        if not isDirected:
            self.graph[to_vertex][from_vertex]=weight
    
    def remove_vertex(self,vertex):
        if vertex in self.graph:
            del self.graph[vertex]
            
        for child in self.graph:
            if vertex in self.graph[child]:
                del self.graph[child][vertex]
                
    def remove_edges(self,from_vertex,to_vertex):
        if from_vertex in self.graph and to_vertex in self.graph[from_vertex]:
            del self.graph[from_vertex][to_vertex] 
        if to_vertex in self.graph and from_vertex in self.graph[to_vertex]:
            del self.graph[to_vertex][from_vertex] 
    
    
graph1=graph()

graph1.add_edges('chennai','bangalore',250)
graph1.add_edges('chennai','mumbai',650)
graph1.add_edges('delhi','punjab',650)
print(graph1.graph)

print('-'* 20)

graph1.remove_edges('delhi','punjab')

print('-'* 20)
graph1.remove_vertex('mumbai')
print(graph1.graph)
