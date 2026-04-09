import os
from directed_edge import DirectedEdge
from digraph import Digraph
from eulerian_cycle import DirectedEulerianCycle

def read_graph(file_name):
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(BASE_DIR, "..", "dados", file_name)
    with open(file_path, "r") as f:
        # remove linhas vazias automaticamente
        lines = [line.strip() for line in f if line.strip()]

    if len(lines) < 2:
        raise ValueError("Arquivo inválido ou vazio.")

    V = int(lines[0])
    E = int(lines[1])

    graph = Digraph(V)

    for line in lines[2:]:
        v, w, weight = map(int, line.split())
        graph.add_edge(DirectedEdge(v, w, weight))

    return graph

def main():
    graph = read_graph("entrada_eulerizada.txt")

    graph.print_degrees()

    if graph.is_balanced():
        print("\nGrafo está balanceado")
    else:
        print("\nGrafo NÃO está balanceado")

    euler = DirectedEulerianCycle(graph)
    euler.print_cycle()


if __name__ == "__main__":
    main()