import networkx as nx
import matplotlib.pyplot as plt


def make_graph(edges: list):
    G = nx.DiGraph()
    for u, v, c in edges:
        G.add_edge(u, v, capacity=c)
    return G


def visualize_graph(G: nx.DiGraph):
    pos = nx.spring_layout(G, seed=2000)
    labels = nx.get_edge_attributes(G, "capacity")
    plt.figure(figsize=(12, 12))
    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=3200,
        font_size=8,
        font_color="white",
        font_weight="bold",
        arrowsize=20,
    )
    nx.draw_networkx_edge_labels(
        G, pos, edge_labels=labels, font_size=8, font_weight="bold"
    )
    plt.show()
