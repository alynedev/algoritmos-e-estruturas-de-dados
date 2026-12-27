# Retorna o caminho mínimo em um grafo com pesos positivos
def lower_cost(costs, processed):
    min_cost = float("inf")
    min_node = None
    for node, cost in costs.items():
        if cost < min_cost and node not in processed:
            min_cost = cost
            min_node = node
    return min_node

def dijkstra(graph, start, end):
    costs = {node: float("inf") for node in graph}
    costs[start] = 0
    parents = {node: None for node in graph}    
    processed = set()
    node = lower_cost(costs, processed)
    while node is not None:
        cost = costs[node]
        for n, weight in graph[node].items():
            new_cost = cost + weight
            if new_cost < costs[n]:
                costs[n] = new_cost
                parents[n] = node
        processed.add(node)
        node = lower_cost(costs, processed)
    path = [end]
    while path[-1] != start:
        path.append(parents[path[-1]])
    path.reverse()
    return costs[end], path

graph = {
    "start": {"a": 6, "b": 2},
    "a": {"end": 1},
    "b": {"a": 3, "end": 5},
    "end": {},
}

min_cost, path = dijkstra(graph, "start", "end")
print(f"Custo mínimo: {min_cost}")
print(f"Caminho: {" -> ".join(path)}")
print("Big O: O(V^2)")