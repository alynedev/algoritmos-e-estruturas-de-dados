# Retorna o caminho mínimo em um grafo com pesos positivos
def lower_cost(costs, processed):
    lower_cost = float("inf")
    lower_node = None
    for node in costs:
        cost = costs[node]
        if cost < lower_cost and node not in processed:
            lower_cost = cost
            lower_node = node
    return lower_node

def dijkstra(graph, costs, parents, start, end):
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
# Hash table pros custos de cada vértice
costs = {
    "a": 6,
    "b": 2,
    "end": float("inf"),
}
# Hash table pros pais de cada vértice
parents = {
    "a": "start",
    "b": "start",
    "end": None,
}

min_cost, path = dijkstra(graph, costs, parents, "start", "end")
print(f"Custo mínimo: {min_cost}")
print(f"Caminho: {" -> ".join(path)}")
print("Big O: O(V^2)")