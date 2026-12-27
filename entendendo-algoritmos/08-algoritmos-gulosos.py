# Resposta aproximada para problema de cobertura de conjuntos (NP-completo)
states_to_cover = set(["ma", "pi", "pe", "al", "pa", "to", "am", "ap"])
stations = {
    "one": set(["pa", "to", "am"]),
    "two": set(["to", "ma", "pi"]),
    "three": set(["pi", "pe", "al"]),
    "four": set(["pe", "al"]),
    "five": set(["pa", "ap"])
}

def greedy(states_to_cover, stations):
    final_stations = set()
    while states_to_cover:
        best_station = None
        states_covered = set()
        for station, states_per_station in stations.items():
            covered = states_to_cover & states_per_station
            if len(covered) > len(states_covered):
                best_station = station
                states_covered = covered
        final_stations.add(best_station)
        states_to_cover -= states_covered
    return final_stations

print(greedy(states_to_cover, stations))
print("Big O: O(n^2)")