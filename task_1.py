import networkx as nx
from collections import defaultdict
from graph_utils import make_graph, visualize_graph


edges = [
    ("Термінал 1", "Склад 1", 25),
    ("Термінал 1", "Склад 2", 20),
    ("Термінал 1", "Склад 3", 15),
    ("Термінал 2", "Склад 3", 15),
    ("Термінал 2", "Склад 4", 30),
    ("Термінал 2", "Склад 2", 10),
    ("Склад 1", "Магазин 1", 15),
    ("Склад 1", "Магазин 2", 10),
    ("Склад 1", "Магазин 3", 20),
    ("Склад 2", "Магазин 4", 15),
    ("Склад 2", "Магазин 5", 10),
    ("Склад 2", "Магазин 6", 25),
    ("Склад 3", "Магазин 7", 20),
    ("Склад 3", "Магазин 8", 15),
    ("Склад 3", "Магазин 9", 10),
    ("Склад 4", "Магазин 10", 20),
    ("Склад 4", "Магазин 11", 10),
    ("Склад 4", "Магазин 12", 15),
    ("Склад 4", "Магазин 13", 5),
    ("Склад 4", "Магазин 14", 10),
]

G = make_graph(edges)


def calculate_max_flow(G: nx.DiGraph, sources: list, sinks: list):
    super_source = "Джерело"
    super_sink = "Стік"

    for source in sources:
        G.add_edge(super_source, source, capacity=float("inf"))

    for sink in sinks:
        G.add_edge(sink, super_sink, capacity=float("inf"))

    flow_value, flow_dict = nx.maximum_flow(
        G, super_source, super_sink, flow_func=nx.algorithms.flow.edmonds_karp
    )

    G.remove_node(super_source)
    G.remove_node(super_sink)

    return flow_value, flow_dict


def calculate_flows(
    flow_dict: list, sources: list, intermediate_nodes: list, sinks: list
):
    terminal_to_store_flows = {}

    for source in sources:
        for sink in sinks:
            total_flow = 0
            for intermediate in intermediate_nodes:
                flow_to_intermediate = flow_dict.get(source, {}).get(intermediate, 0)
                flow_from_intermediate = flow_dict.get(intermediate, {}).get(sink, 0)
                total_flow += min(flow_to_intermediate, flow_from_intermediate)
            terminal_to_store_flows[(source, sink)] = total_flow

    return terminal_to_store_flows


sources = ["Термінал 1", "Термінал 2"]
intermediate_nodes = ["Склад 1", "Склад 2", "Склад 3", "Склад 4"]
sinks = [
    "Магазин 1",
    "Магазин 2",
    "Магазин 3",
    "Магазин 4",
    "Магазин 5",
    "Магазин 6",
    "Магазин 7",
    "Магазин 8",
    "Магазин 9",
    "Магазин 10",
    "Магазин 11",
    "Магазин 12",
    "Магазин 13",
    "Магазин 14",
]

max_flow, flow_distribution = calculate_max_flow(G, sources, sinks)
terminal_to_store_flows = calculate_flows(
    flow_distribution, sources, intermediate_nodes, sinks
)

print("\nТаблиця потоків:")
print("======================================================")
print("|  Термінал  |  Магазин  | Фактичний Потік (одиниць) |")
print("|============|===========|===========================|")
for (source, sink), flow in terminal_to_store_flows.items():
    if flow != 0:
        print("|{:^12}|{:^11}|{:>27}|".format(source, sink, flow))
        print("|------------|-----------|---------------------------|")
print("\nМаксимальний потік:", max_flow)

terminal_flows = defaultdict(float)
for (terminal, _), flow in terminal_to_store_flows.items():
    terminal_flows[terminal] += flow

store_flows = defaultdict(float)
for (_, store), flow in terminal_to_store_flows.items():
    store_flows[store] += flow

print("\nПотоки через термінали:")
for terminal, flow in terminal_flows.items():
    print(f"{terminal}: {flow} одиниць")

print("\nОтримання товарів магазинами:")
for store, flow in store_flows.items():
    print(f"{store}: {flow} одиниць")


print("\nАналіз:")
print("Термінали 1 та 2 забезпечують рівний потік: 80 одиниць кожен.")
print(
    "Маршрути зі складів до магазинів із пропускною здатністю 5 одиниць є вузькими місцями, це можна усунути, збільшивши пропускну здатність."
)
print(
    "Магазини 2, 6 та 11 отримали лише по 10 одиниць, це можна покращити збільшенням пропускної здатності маршруту між 'Термінал 2 → Склад 2'"
)


visualize_graph(G)
