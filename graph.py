# Graph representation using a dictionary

# graph = {
#     "A": ["B", "C"],
#     "B": ["A", "D"],
#     "C": ["A"],
#     "D": ["B"]
# }

# print(graph["A"])
# print(len(graph["A"]))
# print(list(graph))

# Building a graph using code

graph = {}

def add_node(node):
    if node not in graph:
        graph[node] = []

def add_edge(u, v):
    add_node(u)
    add_node(v)
    graph[u].append(v)
    graph[v].append(u)

add_edge("A", "B")
add_edge("A", "C")
add_edge("B", "D")

# print(graph)

# Lets wrap everything in Class
class Graph: 
    def __init__(self, directed=False):
        self.graph = {}
        self.directed = directed

    def add_node(self, node):
        if node not in self.graph:
            self.graph[node] = []

    def add_edge(self, u, v):
        self.add_node(u)
        self.add_node(v)
        self.graph[u].append(v)
        if not self.directed:
            self.graph[v].append(u)

    def neighbours(self, node):
        return self.graph.get(node, [])

    def __str__(self):
        return "\n".join(f"{n} -> {nbrs}" for n, nbrs in self.graph.items())

    def bfs(self, start):
        visited = [start]
        queue = [start]

        while queue:
            node = queue.pop(0)
            for nbrs in self.neighbours(node):
                if nbrs not in visited:
                    visited.append(nbrs)
                    queue.append(nbrs)
        return visited


g = Graph()
g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
print(g.bfs("A"))

# print(f"BFS: {g}")


# Directed version
# graph = {
#     "A": ["B", "C"],
#     "B": ["D"],
#     "C": [],
#     "D":[]
# }

directed_graph = Graph(directed=True)
directed_graph.add_edge("A", "B")
directed_graph.add_edge("A", "C")
directed_graph.add_edge("B", "D")
# print(directed_graph)
    