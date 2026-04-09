from collections import defaultdict

class Digraph:
    def __init__(self, V):
        self.V = V
        self.adj = defaultdict(list)
        self.in_degree = [0] * V
        self.out_degree = [0] * V

    def add_edge(self, edge):
        v = edge.from_vertex()
        w = edge.to_vertex()

        self.adj[v].append(edge)
        self.out_degree[v] += 1
        self.in_degree[w] += 1

    def get_adj(self, v):
        return self.adj[v]

    def vertices(self):
        return range(self.V)

    def print_degrees(self):
        print("\nGraus dos vértices:")
        for v in self.vertices():
            print(f"V{v} -> saída: {self.out_degree[v]}, entrada: {self.in_degree[v]}")

    def is_balanced(self):
        for v in self.vertices():
            if self.in_degree[v] != self.out_degree[v]:
                return False
        return True