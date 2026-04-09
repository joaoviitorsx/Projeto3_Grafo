class DirectedEulerianCycle:
    def __init__(self, graph):
        self.graph = graph
        self.cycle = []
        self.cost = 0

        if not graph.is_balanced():
            print("Grafo NÃO é euleriano")
            return

        self._find_cycle()

    def _find_cycle(self):
        stack = []
        local_adj = {v: list(self.graph.get_adj(v)) for v in self.graph.vertices()}

        start = 0
        stack.append(start)

        path = []

        while stack:
            v = stack[-1]

            if local_adj[v]:
                edge = local_adj[v].pop()
                stack.append(edge.to_vertex())
            else:
                path.append(stack.pop())

        self.cycle = path[::-1]
        self._calculate_cost()

    def _calculate_cost(self):
        total = 0

        local_adj = {v: list(self.graph.get_adj(v)) for v in self.graph.vertices()}

        for i in range(len(self.cycle) - 1):
            v = self.cycle[i]
            w = self.cycle[i + 1]

            for idx, edge in enumerate(local_adj[v]):
                if edge.to_vertex() == w:
                    total += edge.get_weight()
                    local_adj[v].pop(idx)
                    break

        self.cost = total

    def print_cycle(self):
        print("\n=== RESULTADO ===")
        print("Circuito Euleriano encontrado:")

        for i in range(len(self.cycle) - 1):
            print(f"{self.cycle[i]} -> {self.cycle[i+1]}")

        print("\nCaminho completo:")
        print(" -> ".join(map(str, self.cycle)))

        print(f"\nCusto total do circuito: {self.cost}")