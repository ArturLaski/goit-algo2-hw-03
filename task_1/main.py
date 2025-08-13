import networkx as nx
from typing import Dict, Tuple, List

def build_graph() -> nx.DiGraph:
    """
    Tworzy skierowany graf sieci logistycznej.
    """
    G = nx.DiGraph()
    
    edges = [
        ("Terminal 1", "Magazyn 1", 25),
        ("Terminal 1", "Magazyn 2", 20),
        ("Terminal 1", "Magazyn 3", 15),
        ("Terminal 2", "Magazyn 3", 15),
        ("Terminal 2", "Magazyn 4", 30),
        ("Terminal 2", "Magazyn 2", 10),
        ("Magazyn 1", "Sklep 1", 15),
        ("Magazyn 1", "Sklep 2", 10),
        ("Magazyn 1", "Sklep 3", 20),
        ("Magazyn 2", "Sklep 4", 15),
        ("Magazyn 2", "Sklep 5", 10),
        ("Magazyn 2", "Sklep 6", 25),
        ("Magazyn 3", "Sklep 7", 20),
        ("Magazyn 3", "Sklep 8", 15),
        ("Magazyn 3", "Sklep 9", 10),
        ("Magazyn 4", "Sklep 10", 20),
        ("Magazyn 4", "Sklep 11", 10),
        ("Magazyn 4", "Sklep 12", 15),
        ("Magazyn 4", "Sklep 13", 5),
        ("Magazyn 4", "Sklep 14", 10),
    ]

    for u, v, capacity in edges:
        G.add_edge(u, v, capacity=capacity)
    
    return G

def compute_max_flow(G: nx.DiGraph, sources: List[str], sinks: List[str]) -> Tuple[int, Dict[str, Dict[str, int]]]:
    """
    Oblicza maksymalny przepływ w sieci logistycznej.
    """
    super_source, super_sink = "Źródło", "Ujście"
    
    for source in sources:
        G.add_edge(super_source, source, capacity=float('inf'))
    for sink in sinks:
        G.add_edge(sink, super_sink, capacity=float('inf'))
    
    flow_value, flow_dict = nx.maximum_flow(G, super_source, super_sink, flow_func=nx.algorithms.flow.edmonds_karp)
    
    G.remove_node(super_source)
    G.remove_node(super_sink)
    
    return flow_value, flow_dict

def calculate_terminal_to_store_flows(flow_dict: Dict[str, Dict[str, int]], sources: List[str], intermediate_nodes: List[str], sinks: List[str]) -> Dict[Tuple[str, str], int]:
    """
    Oblicza rzeczywiste przepływy między terminalami a sklepami.
    """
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

def main() -> None:
    """Główna funkcja programu."""
    G = build_graph()
    sources = ["Terminal 1", "Terminal 2"]
    intermediate_nodes = ["Magazyn 1", "Magazyn 2", "Magazyn 3", "Magazyn 4"]
    sinks = [
        "Sklep 1", "Sklep 2", "Sklep 3", "Sklep 4", "Sklep 5", "Sklep 6",
        "Sklep 7", "Sklep 8", "Sklep 9", "Sklep 10", "Sklep 11", "Sklep 12",
        "Sklep 13", "Sklep 14"
    ]
    
    max_flow, flow_distribution = compute_max_flow(G, sources, sinks)
    print(f"Maksymalny przepływ przez całą sieć: {max_flow}")
    
    terminal_to_store_flows = calculate_terminal_to_store_flows(flow_distribution, sources, intermediate_nodes, sinks)
    print("Tabela przepływów między terminalami a sklepami:")
    for (source, sink), flow in terminal_to_store_flows.items():
        print(f"{source} -> {sink}: {flow}")

if __name__ == "__main__":
    main()
